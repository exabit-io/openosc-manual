{#! fingerprint: a8999333303c88fc !#}
{#! sources: src:src/application/instruments/meter_log.cpp; src:src/application/settings/actions.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Deletes every saved multimeter session on the instrument. The confirmation is titled {{ says("Saved sessions") }}, and the
files it counts are named SES, followed by a number. The notice shows how many files there are and the pattern of their names. The confirmation opens on Cancel, and the deletion
runs only when you choose {{ says("Delete all") }}. If there are no files, the screen says {{ says("No DMM sessions") }} and asks nothing.
If a log is being written, the screen says {{ says("Finish active operations first") }} and does nothing.

**What can go wrong.** A deleted session cannot be brought back by the instrument. Copy the files you want to keep to your
computer first. {{ ref("dmm-tools/saved-logs", "Read and delete saved readings") }} tells how to look at them first.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Files & USB", "Clear files", "Saved sessions") }} (Clear files is on the {{ row_page("settings/files-and-usb/clear-files") }} page of Files & USB) and press {{ key("MENU") }}.
3. Choose {{ says("Delete all") }} and press {{ key("MENU") }}, or press {{ key("F4") }} to keep the files.
