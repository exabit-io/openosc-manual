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
#include "openosc/ui/editors/meter_properties.hpp"
#include "openosc/ui/editors/meter_voltage_warning_properties.hpp"
#include "openosc/ui/editors/scope_actions.hpp"
#include "openosc/ui/editors/scope_appearance_properties.hpp"
#include "openosc/ui/editors/scope_editor.hpp"
#include "openosc/ui/editors/trigger_editor.hpp"
#include "openosc/ui/scope/display_properties.hpp"
#include "openosc/ui/settings/menu.hpp"
#include "openosc/ui/settings/properties.hpp"
#include <cstdio>
#include <cstring>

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
