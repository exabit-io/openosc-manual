// Walks the instrument's panels as built for one board and prints them as JSON. Every panel of the
// firmware is a ui::PropertyList (include/openosc/ui/editors/property_list.hpp): a title and rows, each
// with a name, a kind, a value and, for a choice, its options. tools/inventory.py compiles and runs this
// against the firmware's own objects; nothing here is a copy of a menu, so a row or a choice the
// firmware gains appears in the manual's inventory by itself. What this file does know is which panels
// exist and how each is opened: a panel class the firmware adds has to be added to main() below, and
// tools/inventory.py says so when it finds a PropertyList class that is not named here.
#include "openosc/acquisition/request.hpp"
#include "openosc/power/battery.hpp"
#include "openosc/ui/editors/decoder_properties.hpp"
#include "openosc/ui/editors/generator_editor.hpp"
#include "openosc/ui/editors/measurement_editor.hpp"
#include "openosc/ui/editors/meter_appearance_properties.hpp"
#include "openosc/ui/editors/meter_current_loop_properties.hpp"
#include "openosc/ui/editors/meter_hold_properties.hpp"
#include "openosc/ui/editors/meter_log_properties.hpp"
#include "openosc/ui/editors/meter_menu.hpp"
#include "openosc/ui/editors/meter_properties.hpp"
#include "openosc/ui/editors/meter_qc_properties.hpp"
#include "openosc/ui/editors/meter_voltage_warning_properties.hpp"
#include "openosc/ui/editors/scope_actions.hpp"
#include "openosc/ui/editors/scope_appearance_properties.hpp"
#include "openosc/ui/editors/scope_editor.hpp"
#include "openosc/ui/editors/trigger_editor.hpp"
#include "openosc/ui/editors/waveform_clone_properties.hpp"
#include "openosc/ui/scope/display_properties.hpp"
#include "openosc/ui/settings/menu.hpp"
#include "openosc/ui/settings/properties.hpp"
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <string>
#include <utility>
#include <vector>

using namespace openosc;
using namespace openosc::ui;

static bool first = true;

static void quoted(const char *text) {
    std::putchar('"');
    for (const unsigned char *c = reinterpret_cast<const unsigned char *>(text); *c; ++c) {
        if (*c == '"' || *c == '\\') std::printf("\\%c", *c);
        else if (*c < 0x20) std::printf("\\u%04x", *c);
        else std::putchar(*c);
    }
    std::putchar('"');
}
static const char *kindName(PropertyKind kind) {
    switch (kind) {
    case PropertyKind::Choice: return "choice";
    case PropertyKind::Toggle: return "toggle";
    case PropertyKind::Number: return "number";
    case PropertyKind::Action: return "action";
    case PropertyKind::Page: return "page";
    case PropertyKind::Info: return "information";
    }
    return "unknown";
}
// One panel: `id` is ours and stable (scope/trigger), `variant` the choice that gives this set of rows
// (the trigger type, the decoder's protocol, the generator's shape), empty when there is only one.
// `defaults`: the panel was built from the firmware's own default settings, so each row's value is what a
// new instrument shows. tools/inventory.py records it as the row's default. Say so only for a panel whose
// constructor was read: most of the panels below are opened on a made-up state.
static void panel(const char *id, const char *variant, const PropertyList &list, bool defaults = false) {
    std::printf("%s{\"id\":", first ? "" : ",\n");
    first = false;
    quoted(id);
    std::printf(",\"variant\":");
    quoted(variant);
    std::printf(",\"title\":");
    quoted(list.title());
    std::printf(",\"defaults\":%s,\"soft_key\":%d,\"rows\":[", defaults ? "true" : "false", list.softKey());
    char text[160];
    for (unsigned row = 0; row < list.count(); ++row) {
        if (row) std::putchar(',');
        text[0] = 0;
        list.name(row, text, sizeof text);
        std::printf("{\"name\":");
        quoted(text);
        const PropertyKind kind = list.kind(row);
        std::printf(",\"name_id\":%u,\"kind\":\"%s\"", unsigned(list.nameId(row)), kindName(kind));
        text[0] = 0;
        list.value(row, text, sizeof text);
        std::printf(",\"value\":");
        quoted(text);
        // A toggle's two options are Off and On everywhere; a choice's are its own.
        if (kind == PropertyKind::Choice) {
            std::printf(",\"options\":[");
            for (unsigned option = 0; option < list.options(row); ++option) {
                if (option) std::putchar(',');
                text[0] = 0;
                list.optionName(row, option, text, sizeof text);
                quoted(text);
            }
            std::putchar(']');
        }
        std::putchar('}');
    }
    std::printf("]}");
}
// A panel whose rows depend on one of its choices: one dump per option of that row.
static void variants(const char *id, PropertyList &list, unsigned row) {
    char name[96];
    for (unsigned option = 0; option < list.options(row); ++option) {
        if (!list.choose(row, option)) continue; // Refused in this state (its notice says why): not reachable here.
        name[0] = 0;
        list.optionName(row, option, name, sizeof name);
        panel(id, name, list);
    }
}

// The Settings pages with each row's kind, choices and value under the default preferences. The page's
// place ("Settings / Device / Power") is the variant; tools/inventory.py joins the rows to the features
// of settings_dump.cpp by it.
static void settings(SettingsMenu &menu, const Preferences &preferences) {
    char place[160];
    menu.path(place, sizeof place);
    SettingsProperties rows(menu, preferences, 0);
    panel("settings", place, rows);
    for (unsigned row = 0; row < menu.count(); ++row) {
        if (menu.entry(row).child == SettingsPage::Count) continue;
        menu.select(row);
        menu.enter(row);
        settings(menu, preferences);
        menu.back();
    }
}

// ---- The menus page by page, as the keys show them ("pages" of the output).
//
// The panels above are the flat lists that the firmware's remote control binds to. What the reader sees is
// one page of a menu at a time: some of its rows open another page, and since v0.23.27 a page may show the
// rows of a flat list in another order or only some of them (ui::MappedList). Below, every page is dumped
// once, under a name <panel> or <panel>:<number of the text that names the row it is opened from>, and each
// row that opens a page says which. tools/inventory.py follows these to the paths a reader can walk.
//
// Nothing in the firmware's PropertyList says which page a row opens (the controller decides), so each menu
// below has a function that does. It is asked for every row; for a row of the kind Page it has to answer, with
// a page or with "!" and what the row opens instead (a list of files, a panel no dump can read), or the
// program stops. tools/inventory.py stops when a page that is named was not dumped.
using Use = std::function<void(PropertyList &)>;
using Build = std::function<void(const Use &)>; // Makes the page's list in its starting state and lends it.
using Opens = std::function<std::string(PropertyList &, unsigned)>;

static std::string sub(const char *panel, TextId name) { return std::string(panel) + ":" + std::to_string(unsigned(name)); }
static std::string rowName(const PropertyList &list, unsigned row) {
    char text[160] = "";
    list.name(row, text, sizeof text);
    return text;
}
static std::string optionName(const PropertyList &list, unsigned row, unsigned option) {
    char text[160] = "";
    list.optionName(row, option, text, sizeof text);
    return text;
}
// The rows of a list, to tell whether a choice changes which rows there are. A row whose name only says the
// other input after a choice ("RX CH2 threshold" for "RX CH1 threshold") is the same row.
static std::vector<std::string> rowsOf(const PropertyList &list) {
    std::vector<std::string> names;
    for (unsigned row = 0; row < list.count(); ++row) {
        std::string name = rowName(list, row);
        for (size_t at = 0; (at = name.find("CH", at)) != std::string::npos; at += 2)
            if (at + 2 < name.size() && (name[at + 2] == '1' || name[at + 2] == '2')) name.erase(at + 2, 1);
        names.push_back(name);
    }
    std::sort(names.begin(), names.end());
    return names;
}
// The choice that gives a set of rows other than the page's own: a row and the options that do.
struct When {
    std::string row;
    std::vector<std::string> options;
};
static bool firstPage = true;
static void page(const std::string &id, const std::string &variant, const When &when, PropertyList &list, const Opens &opens) {
    if (!list.count()) return; // The choice takes the page away: no row opens it then.
    std::printf("%s{\"id\":", firstPage ? "" : ",\n");
    firstPage = false;
    quoted(id.c_str());
    std::printf(",\"variant\":");
    quoted(variant.c_str());
    if (!when.row.empty()) {
        std::printf(",\"when\":{\"row\":");
        quoted(when.row.c_str());
        std::printf(",\"options\":[");
        for (size_t option = 0; option < when.options.size(); ++option) {
            if (option) std::putchar(',');
            quoted(when.options[option].c_str());
        }
        std::printf("]}");
    }
    std::printf(",\"title\":");
    quoted(list.title());
    std::printf(",\"rows\":[");
    for (unsigned row = 0; row < list.count(); ++row) {
        const PropertyKind kind = list.kind(row);
        const std::string name = rowName(list, row), opened = opens ? opens(list, row) : "";
        if (kind == PropertyKind::Page && opened.empty()) {
            std::fprintf(stderr, "panels_dump: \"%s\" on the page %s (\"%s\") opens a page that this program does not "
                         "follow: say in tools/inventory/panels_dump.cpp what it opens\n", name.c_str(), id.c_str(), list.title());
            std::exit(1);
        }
        std::printf("%s{\"name\":", row ? "," : "");
        quoted(name.c_str());
        std::printf(",\"name_id\":%u,\"kind\":\"%s\"", unsigned(list.nameId(row)), kindName(kind));
        if (list.separatorAbove(row)) std::printf(",\"line_above\":true");
        if (!opened.empty()) {
            std::printf(opened[0] == '!' ? ",\"elsewhere\":" : ",\"opens\":");
            quoted(opened.c_str() + (opened[0] == '!'));
        }
        if (kind == PropertyKind::Choice) {
            std::printf(",\"options\":[");
            for (unsigned option = 0; option < list.options(row); ++option) {
                if (option) std::putchar(',');
                quoted(optionName(list, row, option).c_str());
            }
            std::putchar(']');
        }
        std::putchar('}');
    }
    std::printf("]}");
}
// Every choice of the page `on` is tried, each from the starting state; where it gives the page `shown` other
// rows than `shown` starts with, that page is dumped once more with the choice. Two choices of one row that
// give the same rows share one dump. `on` and `shown` are one page, or two that share their settings: then
// `shown` is built from the state that `on` was left in. `skip`: the row that already is the variant.
static void choices(const std::string &id, const std::string &variant, const Build &on, const Build &shown, const Opens &opens,
                    int skip = -1) {
    std::vector<std::string> plain;
    unsigned rows = 0;
    on([&](PropertyList &list) { rows = list.count(); });
    shown([&](PropertyList &list) { plain = rowsOf(list); });
    for (unsigned row = 0; row < rows; ++row) {
        if (int(row) == skip) continue;
        std::vector<std::pair<std::vector<std::string>, std::vector<unsigned>>> found;
        When when;
        unsigned options = 0;
        on([&](PropertyList &list) {
            const auto kind = list.kind(row);
            if (kind == PropertyKind::Choice || kind == PropertyKind::Toggle) options = list.options(row);
            when.row = rowName(list, row);
        });
        // A choice is made on one list and seen on the other while the first still lives.
        const auto with = [&](unsigned option, const Use &use) {
            on([&](PropertyList &list) {
                if (list.option(row) == option || !list.choose(row, option)) return;
                if (&on == &shown) use(list); else shown(use);
            });
        };
        for (unsigned option = 0; option < options; ++option)
            with(option, [&](PropertyList &list) {
                const auto names = rowsOf(list);
                if (names == plain) return;
                for (auto &same : found) if (same.first == names) { same.second.push_back(option); return; }
                found.push_back({names, {option}});
            });
        for (const auto &same : found) {
            when.options.clear();
            on([&](PropertyList &list) { for (unsigned option : same.second) when.options.push_back(optionName(list, row, option)); });
            with(same.second.front(), [&](PropertyList &list) { page(id, variant, when, list, opens); });
        }
    }
}
// A page: its rows in the starting state, then with each choice of its own that gives it other rows.
static void pages(const std::string &id, const std::string &variant, const Build &build, const Opens &opens = nullptr, int skip = -1) {
    build([&](PropertyList &list) { page(id, variant, {}, list, opens); });
    choices(id, variant, build, build, opens, skip);
}

static void meterPages(const dmm::Result &reading) {
    using Page = MeterMenu::Page;
    using Row = MeterProperties::Row;
    const char *const id = "meter/measurement";
    // A group's page is named by the row of the first page that opens it.
    std::string groups[unsigned(Page::Count)];
    groups[0] = id;
    const auto name = [&](MeterMenu &menu) {
        for (unsigned row = 0; row < menu.count(); ++row) {
            Page opened;
            if (menu.opensGroup(row, opened)) groups[unsigned(opened)] = sub(id, menu.nameId(row));
        }
    };
    const Opens opens = [&](PropertyList &list, unsigned row) -> std::string {
        auto &menu = static_cast<MeterMenu &>(list);
        Page opened;
        if (menu.opensGroup(row, opened)) return groups[unsigned(opened)];
        switch (menu.entry(row)) { // ApplicationController::meterPanelKeys.
        case MeterMenu::SavedSessions: case MeterMenu::CsvFiles: return "!a list of files";
        case MeterMenu::QcCheck: return "meter/qc"; // Since v0.24.4: the QC check's own list.
        case Row::Layout: return "!the Layout page, one row for each place on the screen";
        case Row::SessionLog: return "meter/session-log";
        case Row::Hold: return "meter/hold";
        case Row::VoltageWarning: return "meter/voltage-warning";
        case Row::CurrentLoop: return "meter/current-loop";
        case Row::Appearance: return "meter/appearance";
        default: return "";
        }
    };
    {
        MeterProperties source(reading);
        MeterMenu menu(source);
        name(menu);
    }
    for (unsigned group = 0; group < unsigned(Page::Count); ++group) {
        if (groups[group].empty()) {
            std::fprintf(stderr, "panels_dump: no row of the multimeter's menu opens its page %u\n", group);
            std::exit(1);
        }
        pages(groups[group], "", [&](const Use &use) {
            MeterProperties source(reading);
            MeterMenu menu(source);
            menu.page(Page(group));
            use(menu);
        }, opens);
    }
    // The first page takes its rows when it is opened, by two switches on the Function keys page.
    MeterProperties kept(reading);
    const Build keys = [&](const Use &use) {
        kept = MeterProperties(reading);
        MeterMenu menu(kept);
        menu.page(Page::FunctionKeys);
        use(menu);
    };
    const Build first = [&](const Use &use) {
        MeterMenu menu(kept);
        menu.page(Page::Root);
        use(menu);
    };
    choices(id, "", keys, first, opens);

    for (unsigned mode = 0; mode < unsigned(dmm::HoldMode::Count); ++mode) {
        dmm::HoldSettings settings;
        settings.mode = dmm::HoldMode(mode);
        pages("meter/hold", MeterHoldProperties::modeName(settings.mode),
              [&](const Use &use) { MeterHoldProperties list(settings); use(list); }, nullptr, MeterHoldProperties::Mode);
    }
    pages("meter/voltage-warning", "", [](const Use &use) { MeterVoltageWarningProperties list; use(list); });
    pages("meter/appearance", "", [](const Use &use) {
        MeterAppearanceProperties list(0, 0, MeterAppearance(), MeterRole::Reading, &Theme::builtin());
        use(list);
    });
    pages("meter/session-log", "", [](const Use &use) { MeterLogProperties list; use(list); },
          [](PropertyList &, unsigned row) -> std::string { return row == MeterLogProperties::Sessions ? "!a list of files" : ""; });
    pages("meter/current-loop", "", [](const Use &use) { MeterCurrentLoopProperties list; use(list); });
    // QC check (v0.24.4), with the check on: Results and Statistics are rows only then. Statistics and Log files
    // are actions that open a view and a list of files (ApplicationController::meterQcKeys).
    pages("meter/qc", "", [](const Use &use) {
        dmm::QcSettings on;
        on.enabled = true;
        MeterQcProperties list(on);
        use(list);
    }, [](PropertyList &list, unsigned row) -> std::string {
        switch (static_cast<MeterQcProperties &>(list).row(row)) {
        case MeterQcProperties::Row::Statistics: return "!the QC statistics";
        case MeterQcProperties::Row::Files: return "!a list of files";
        default: return "";
        }
    });
}

static std::string displayPage(plot::Controls::Group group) { // MATH has no text: its name is the same in every language.
    return group == plot::Controls::Group::Math ? "scope/display:math" : sub("scope/display", plot::Controls::groupId(unsigned(group)));
}
static void scopePages(const ScopeRequest &request, const plot::Options &options) {
    using Group = plot::Controls::Group;
    // Analyze (ApplicationController::analyzeKeys).
    const auto analyzePage = [](AnalyzeMenu::Page page) {
        return page == AnalyzeMenu::Page::Root ? std::string("scope/analyze")
             : sub("scope/analyze", page == AnalyzeMenu::Page::Save ? TextId::ScopeSaveWaveform : TextId::ScopePositionAndReset);
    };
    static_assert(unsigned(AnalyzeMenu::Page::Count) == 3, "Analyze has another page: name it in analyzePage");
    const Opens analyze = [&](PropertyList &list, unsigned row) -> std::string {
        const unsigned action = static_cast<AnalyzeMenu &>(list).map(row);
        if (const auto opened = AnalyzeMenu::opens(action); opened != AnalyzeMenu::Page::Count) return analyzePage(opened);
        switch (action) {
        case ScopeActions::Display: return "scope/display";
        case ScopeActions::Measurements: return "scope/measurements";
        case ScopeActions::Acquisition: return "scope/acquisition";
        case ScopeActions::Decoder: return "scope/decoder";
        case ScopeActions::Bode: return "!the setup page of the Bode analyzer";
        case ScopeActions::Spectrum: return displayPage(Group::Fft); // An action: it also changes the view.
        case ScopeActions::Eye: return displayPage(Group::Eye);
        case ScopeActions::Clone: return "scope/waveform-clone"; // Since v0.24.4.
        default: return "";
        }
    };
    for (unsigned page = 0; page < unsigned(AnalyzeMenu::Page::Count); ++page)
        pages(analyzePage(AnalyzeMenu::Page(page)), "", [&](const Use &use) {
            ScopeActions actions(options);
            AnalyzeMenu menu(actions, AnalyzeMenu::Page(page));
            use(menu);
        }, analyze);
    {   // In a view with a spectrum the FFT row has another name (ScopeActions, spectrum_).
        plot::Options spectrum = options;
        spectrum.mode = plot::Mode::Spectrum;
        ScopeActions actions(spectrum);
        AnalyzeMenu menu(actions, AnalyzeMenu::Page::Root);
        const When when{tr(TextId::ControlsView), {"FFT"}};
        page("scope/analyze", "", when, menu, analyze);
    }
    // Waveform clone (v0.24.4): its own list, over a draft as the controller keeps one while the panel is open.
    // With the time cursors on, every Part can be chosen.
    pages("scope/waveform-clone", "", [](const Use &use) {
        static CloneDraft draft;
        draft = CloneDraft();
        draft.cursors = true;
        WaveformCloneProperties list(&draft);
        use(list);
    });
    // Channel.
    const auto channelPage = [](ChannelMenu::Page page) {
        return page == ChannelMenu::Page::Root ? std::string("scope/channel")
             : sub("scope/channel", page == ChannelMenu::Page::Trace ? TextId::ControlsTrace : TextId::ScopeDigitalAdjustments);
    };
    static_assert(unsigned(ChannelMenu::Page::Count) == 3, "Channel has another page: name it in channelPage");
    for (unsigned page = 0; page < unsigned(ChannelMenu::Page::Count); ++page)
        pages(channelPage(ChannelMenu::Page(page)), "", [&](const Use &use) {
            ChannelEditor editor;
            editor.begin(request, options, 0);
            ChannelMenu menu(editor, ChannelMenu::Page(page));
            use(menu);
        }, [&](PropertyList &list, unsigned row) -> std::string {
            const auto opened = ChannelMenu::opens(static_cast<ChannelMenu &>(list).map(row));
            return opened == ChannelMenu::Page::Count ? "" : channelPage(opened);
        });
    pages("scope/acquisition", "", [&](const Use &use) {
        AcquisitionEditor editor;
        editor.begin(request, options, 0);
        AcquisitionMenu menu(editor);
        use(menu);
    });
    pages("scope/measurements", "", [](const Use &use) {
        MeasurementEditor editor;
        editor.begin(scope::ReadoutSelection{});
        MeasurementsMenu menu(editor);
        use(menu);
    }, [](PropertyList &, unsigned row) { return row == MeasurementsMenu::CounterRow ? displayPage(Group::Counter) : std::string(); });
    // Trigger, with a calibrated input: a level is then in volts and has its plain name.
    scope::FrameMetadata metadata;
    for (auto &input : metadata.channels) { input.calibrated = true; input.voltsPerCode = 0.02; }
    const auto triggerPage = [](TriggerEditor::Page page) {
        return page == TriggerEditor::Page::Root ? std::string("scope/trigger")
             : sub("scope/trigger", page == TriggerEditor::Page::Timing ? TextId::ScopeTriggerTiming : TextId::TriggerVideo);
    };
    const auto withTrigger = [&](TriggerEditor::Page page, unsigned type, const Use &use) {
        TriggerEditor list;
        list.begin(scope::TriggerSettings{});
        list.calibration(metadata);
        list.sources(true, true);
        list.choose(list.row(TriggerEditor::Type), type);
        list.page(page);
        use(list);
    };
    std::vector<std::string> types;
    unsigned typeRow = 0;
    withTrigger(TriggerEditor::Page::Root, 0, [&](PropertyList &list) {
        typeRow = static_cast<TriggerEditor &>(list).row(TriggerEditor::Type);
        for (unsigned type = 0; type < list.options(typeRow); ++type) types.push_back(optionName(list, typeRow, type));
    });
    for (const auto page : {TriggerEditor::Page::Root, TriggerEditor::Page::Timing, TriggerEditor::Page::Video})
        for (unsigned type = 0; type < types.size(); ++type) {
            bool has = false; // A type without the page shows the first page in its place.
            withTrigger(page, type, [&](PropertyList &list) { has = static_cast<TriggerEditor &>(list).page() == page; });
            if (!has) continue;
            pages(triggerPage(page), types[type], [&](const Use &use) { withTrigger(page, type, use); },
                  [&](PropertyList &list, unsigned row) -> std::string {
                      const auto opened = TriggerEditor::opens(static_cast<TriggerEditor &>(list).field(row));
                      return opened == TriggerEditor::Page::Root ? "" : triggerPage(opened);
                  }, page == TriggerEditor::Page::Root ? int(typeRow) : -1);
        }
    // Display: its list, then the page of each group that a list opens (Channel is the remote control's alone).
    const Opens display = [](PropertyList &list, unsigned row) -> std::string {
        if (!static_cast<DisplayProperties &>(list).listing()) return "";
        const auto entry = DisplayProperties::Entry(row);
        if (const auto group = DisplayProperties::group(entry); group != Group::Count) return displayPage(group);
        return entry == DisplayProperties::Entry::Layout ? "!the Layout page, one row for each place on the screen"
             : entry == DisplayProperties::Entry::Colors ? "scope/colors" : "";
    };
    pages("scope/display", "", [&](const Use &use) {
        plot::Controls controls;
        controls.options = options;
        DisplayProperties list(controls);
        use(list);
    }, display);
    for (unsigned group = 0; group < unsigned(Group::Count); ++group) {
        if (Group(group) == Group::Channel) continue;
        pages(displayPage(Group(group)), "", [&](const Use &use) {
            plot::Controls controls;
            controls.options = options;
            controls.group = Group(group);
            controls.listing = false;
            DisplayProperties list(controls);
            use(list);
        }, display);
    }
    pages("scope/colors", "", [](const Use &use) { ScopeAppearanceProperties list(Theme::builtin()); use(list); });
}
// The decoder's three pages for every protocol. Its pages share their settings: a choice on Protocol settings
// can change the rows of Thresholds (CAN from the bus itself instead of a receiver's output).
static void decoderPages() {
    using Page = DecoderProperties::Page;
    const auto id = [](Page page) {
        return page == Page::Main ? std::string("scope/decoder")
             : sub("scope/decoder", page == Page::Protocol ? TextId::DecoderProtocolSettings : TextId::DecoderThresholds);
    };
    const Opens opens = [&](PropertyList &list, unsigned row) -> std::string {
        const auto opened = DecoderProperties::opens(static_cast<DecoderProperties &>(list).row(row));
        return opened == Page::Main ? "" : id(opened);
    };
    for (unsigned protocol = 0; protocol < unsigned(decoding::Protocol::Count); ++protocol) {
        decoding::Settings start;
        start.protocol = decoding::Protocol(protocol);
        start.enabled = protocol != 0;
        const std::string name = DecoderProperties::protocolName(start.protocol);
        DecoderProperties *open = nullptr; // The page a choice is being made on.
        const auto build = [&](Page page) -> Build {
            return [&, page](const Use &use) {
                DecoderProperties list(open ? open->settings() : start, page);
                use(list);
            };
        };
        const Build main = build(Page::Main), settings = build(Page::Protocol), thresholds = build(Page::Thresholds);
        pages(id(Page::Main), name, main, opens, 0);
        for (const Page page : {Page::Protocol, Page::Thresholds})
            if (DecoderProperties(start, page).count()) pages(id(page), name, page == Page::Protocol ? settings : thresholds, opens);
        const Build chosen = [&](const Use &use) {
            DecoderProperties list(start, Page::Protocol);
            open = &list;
            use(list);
            open = nullptr;
        };
        const Build opened[] = {main, thresholds};
        choices(id(Page::Main), name, chosen, opened[0], opens);
        choices(id(Page::Thresholds), name, chosen, opened[1], opens);
    }
}
static void generatorPages() {
    using Page = GeneratorEditor::Page;
    using Row = GeneratorEditor::Row;
    const Opens opens = [](PropertyList &list, unsigned row) -> std::string {
        switch (static_cast<GeneratorEditor &>(list).row(row)) { // ApplicationController, generator_editor_keys.cpp.
        case Row::File: return "!a list of files";
        case Row::Layout: return "!the Layout page, one row for each place on the screen";
        case Row::Program: return "generator/program";
        default: return "";
        }
    };
    GeneratorEditor wave;
    wave.begin(generator::Settings{}, Page::Wave);
    const std::pair<Page, const char *> all[] = {{Page::Wave, "generator/wave"}, {Page::Parameters, "generator/parameters"},
                                                 {Page::Program, "generator/program"}};
    for (const auto &shown : all)
        for (unsigned shape = 0; shape < wave.options(0); ++shape) {
            GeneratorEditor chosen;
            chosen.begin(generator::Settings{}, Page::Wave);
            if (!chosen.choose(0, shape)) continue;
            const Build build = [&](const Use &use) {
                GeneratorEditor list;
                list.begin(chosen.settings(), shown.first);
                use(list);
            };
            bool has = false;
            build([&](PropertyList &list) { has = list.count() != 0; });
            if (has) pages(shown.second, optionName(wave, 0, shape), build, opens, shown.first == Page::Wave ? 0 : -1);
        }
}

int main() {
    std::printf("{\"panels\":[\n");
    const Preferences preferences;
    SettingsMenu menu;
    menu.open();
    settings(menu, preferences);

    // ---- The multimeter: MENU opens MEASUREMENT; Hold, Voltage warning, Appearance and Session log are its pages.
    dmm::Result reading;
    reading.sequence = 1;
    reading.kind = dmm::Kind::Dc;
    reading.range = dmm::RangeMode::Auto;
    std::strcpy(reading.unit, "V");
    std::strcpy(reading.rawUnit, "V");
    std::strcpy(reading.mainText, "12.345");
    reading.decimals = 3;
    reading.rawMagnitude = 12345;
    reading.primary = {12.345, Quantity::Voltage, DataStatus::Ok};
    MeterProperties measurement(reading);
    panel("meter/measurement", "", measurement);
    MeterHoldProperties hold;
    variants("meter/hold", hold, MeterHoldProperties::Mode);
    MeterVoltageWarningProperties warning; // Its constructor takes dmm::VoltageWarning's own defaults.
    panel("meter/voltage-warning", "", warning, true);
    MeterAppearanceProperties appearance(0, 0, MeterAppearance(), MeterRole::Reading, &Theme::builtin());
    panel("meter/appearance", "", appearance);
    MeterLogProperties log;
    panel("meter/session-log", "", log);
    MeterCurrentLoopProperties loop; // Measurement > 4-20 mA loop (v0.23.30): its constructor takes the defaults.
    panel("meter/current-loop", "", loop);
    dmm::QcSettings checking; // Measurement > QC check (v0.24.4): with the check on, every row is there.
    checking.enabled = true;
    MeterQcProperties qc(checking);
    variants("meter/qc", qc, qc.index(MeterQcProperties::Row::Method));

    // ---- The oscilloscope: F4 opens ANALYZE, whose pages are Display, Measurements, Layout, Colors,
    // Acquisition and Decoder; F1 opens Channel and F3 Trigger.
    plot::Options options;
    ScopeActions analyze(options);
    panel("scope/analyze", "", analyze);
    ScopeRequest request{};
    ChannelEditor channel;
    channel.begin(request, options, 0);
    panel("scope/channel", "", channel);
    AcquisitionEditor acquisition;
    acquisition.begin(request, options, 0);
    panel("scope/acquisition", "", acquisition);
    TriggerEditor trigger;
    trigger.begin(scope::TriggerSettings{});
    trigger.sources(true, true);
    variants("scope/trigger", trigger, trigger.row(TriggerEditor::Type));
    MeasurementEditor measurements;
    measurements.begin(scope::ReadoutSelection{});
    panel("scope/measurements", "", measurements);
    plot::Controls controls;
    DisplayProperties display(controls);
    panel("scope/display", "", display);
    for (unsigned group = 0; group < unsigned(plot::Controls::Group::Count); ++group) {
        controls.group = plot::Controls::Group(group);
        controls.listing = false;
        panel("scope/display", plot::Controls::groupName(group), display);
    }
    ScopeAppearanceProperties colors(Theme::builtin());
    panel("scope/colors", "", colors);
    DecoderProperties decoder;
    variants("scope/decoder", decoder, unsigned(DecoderProperties::Row::Protocol));
    static CloneDraft cloneDraft; // Analyze > Waveform clone (v0.24.4).
    cloneDraft.cursors = true;
    WaveformCloneProperties clone(&cloneDraft);
    panel("scope/waveform-clone", "", clone);

    // ---- The generator: the Wave panel on the scope screen and the generator screen's own rows.
    generator::Settings signal;
    GeneratorEditor wave;
    wave.begin(signal, GeneratorEditor::Page::Wave);
    variants("generator/wave", wave, 0);
    // The generator screen's own rows do not start with the shape: one dump per shape set from outside. Since
    // v0.24 the editor has a third page, Sweep / Burst, on a board whose generator can do them; it has no rows on
    // the other board, and a panel without rows is not dumped.
    for (unsigned shape = 0; shape < wave.options(0); ++shape) {
        GeneratorEditor chosen;
        chosen.begin(signal, GeneratorEditor::Page::Wave);
        if (!chosen.choose(0, shape)) continue;
        char name[96] = "";
        chosen.optionName(0, shape, name, sizeof name);
        GeneratorEditor parameters;
        parameters.begin(chosen.settings(), GeneratorEditor::Page::Parameters);
        panel("generator/parameters", name, parameters);
        GeneratorEditor program;
        program.begin(chosen.settings(), GeneratorEditor::Page::Program);
        if (program.count()) panel("generator/program", name, program);
    }
    std::printf("\n],\"pages\":[\n");
    meterPages(reading);
    scopePages(request, options);
    decoderPages();
    generatorPages();
    // Limits and constants of the firmware that no row shows but the text has to state. Each is read from the
    // firmware's own header here, so the manual never types one: {{ constant("voltage_warning.min_volts") }}.
    std::printf("\n],\"constants\":{");
    std::printf("\"voltage_warning.min_volts\":%u,\"voltage_warning.max_volts\":%u,\"voltage_warning.release_percent\":%d",
                unsigned(dmm::VoltageWarning::MinVolts), unsigned(dmm::VoltageWarning::MaxVolts),
                int(dmm::VoltageWarning::Release * 100 + 0.5));
    // The slowest-to-fastest edge of Roll: the smallest time per division at which a request with Rolling Auto
    // on and an Edge trigger in Auto mode rolls. ScopeRequest::rolling() holds the rule; it is asked, not read.
    {
        ScopeRequest request;
        request.rollAuto = true;
        request.trigger.mode = scope::TriggerMode::Auto;
        uint64_t low = 1, high = 100000000000ULL;  // 1 ns and 100 s per division
        request.timebaseNs = high;
        if (!request.rolling() || request.trigger.qualified()) {
            std::fprintf(stderr, "panels_dump: a default Edge trigger in Auto mode no longer rolls at 100 s/div\n");
            return 1;
        }
        while (low < high) {
            request.timebaseNs = low + (high - low) / 2;
            if (request.rolling()) high = request.timebaseNs; else low = request.timebaseNs + 1;
        }
        std::printf(",\"roll.from_ms_per_div\":%llu", static_cast<unsigned long long>(low / 1000000));
    }
    // The cell's levels as the battery gauge holds them (include/openosc/power/battery.hpp): the low verdict, the
    // 100 % point, "full", and the bounds of the user's trim. In millivolts, as the firmware keeps them.
    std::printf(",\"battery.low_mv\":%u,\"battery.top_mv\":%u,\"battery.full_mv\":%u,\"battery.no_cell_mv\":%u",
                unsigned(power::BatteryGauge::LowMv), unsigned(power::BatteryGauge::TopMv),
                unsigned(power::BatteryGauge::FullMv), unsigned(power::BatteryGauge::NoCellMv));
    std::printf(",\"battery.trim_offset_mv\":%d,\"battery.trim_gain_permille\":%d",
                power::BatteryGauge::TrimOffsetMv, power::BatteryGauge::TrimGainPermille);
    std::printf("}}\n");
    return 0;
}
