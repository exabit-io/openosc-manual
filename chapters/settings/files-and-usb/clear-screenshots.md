{#! fingerprint: f6edd0126b7c1b72 !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Deletes every screenshot in `/openosc/SCREENSHOTS`. The confirmation {{ says("CLEAR SCREENSHOTS?") }} opens on
Cancel, and the deletion runs only when you choose {{ says("Delete all screenshots") }}. The row does nothing while a
screenshot is being saved, and the notice {{ says("Finish screenshot first") }} says so.

Keeping screenshots on a computer before you clear them is taught in {{ ref("files/screenshots", "Screenshots") }}.
