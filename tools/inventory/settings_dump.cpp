// Walks the firmware's own Settings menu (ui::SettingsMenu, src/ui/settings/catalog.cpp) as built for one
// board and prints it as JSON. manual/tools/inventory.py compiles and runs it; nothing here is a copy of
// the menu, so a row added to the firmware appears in the manual's inventory by itself.
#include "openosc/ui/settings/menu.hpp"
#include <cstdio>

using namespace openosc;
using namespace openosc::ui;

static void quoted(const char *text) {
    std::putchar('"');
    for (; *text; ++text) {
        if (*text == '"' || *text == '\\') std::putchar('\\');
        std::putchar(*text);
    }
    std::putchar('"');
}
static void page(SettingsMenu &menu) {
    std::printf("{\"title\":");
    quoted(menu.title());
    std::printf(",\"title_id\":%u,\"page\":%u,\"information\":%s,\"rows\":[", unsigned(menu.titleId()),
                unsigned(menu.page()), menu.information() ? "true" : "false");
    for (unsigned row = 0; row < menu.count(); ++row) {
        const SettingsEntry entry = menu.entry(row);
        if (row) std::putchar(',');
        std::printf("{\"name\":");
        quoted(tr(entry.name));
        std::printf(",\"name_id\":%u,\"action\":%u", unsigned(entry.name), unsigned(entry.action));
        if (entry.child != SettingsPage::Count) {
            menu.select(row);
            menu.enter(row);
            std::printf(",\"child\":");
            page(menu);
            menu.back();
        }
        std::putchar('}');
    }
    std::printf("]}");
}
int main() {
    SettingsMenu menu;
    menu.open();
    page(menu);
    std::putchar('\n');
    return 0;
}
