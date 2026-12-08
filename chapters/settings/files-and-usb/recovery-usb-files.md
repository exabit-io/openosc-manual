{#! fingerprint: ac7df2d045ab98ef !#}
{#! sources: wiki:Recovery; wiki:Settings-Menu; src:src/application/settings/recovery.cpp; src:src/application/settings/actions.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Restarts the instrument into {{ ref("install/recovery", "Recovery") }}. In Recovery the drive appears as a USB drive
on a computer, so you can copy files on and off it, and install a firmware file. The firmware steps are in
{{ ref("install/updating", "Updating later") }}, and the items on Recovery's own menu are in
{{ ref("troubleshooting/recovery-screens", "Recovery") }}.

Recovery can also write to the drive: it installs, backs up, repairs and formats. Before any of these,
{{ ref("install/empty-drive#save", "Save your files first") }}.

The confirmation {{ says("OPEN RECOVERY?") }} opens on Cancel, and {{ key("F4") }} also cancels. Before Recovery
opens, the instrument saves its settings.
