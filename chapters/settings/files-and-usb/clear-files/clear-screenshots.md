{#! fingerprint: 82639c7f25bdb64c !#}
{#! sources: wiki:Screenshots-and-Captures; wiki:Settings-Menu; src:src/application/settings/actions.cpp; src:src/application/confirmation.cpp; src:locales/en.json !#}
Deletes every screenshot in `/openosc/SCREENSHOTS`. Before it asks, the row counts the files. The confirmation
{{ says("CLEAR SCREENSHOTS?") }} then says how many there are and where, for example 12 PNG/BMP screenshots in
`/openosc/SCREENSHOTS`, and opens on Cancel. The deletion runs only when you choose {{ says("Delete all screenshots") }}.
If there are none, the row says {{ says("No screenshots") }} and asks nothing. The row does nothing while a
screenshot is being saved, and the notice {{ says("Finish screenshot first") }} says so.

Keeping screenshots on a computer before you clear them is taught in {{ ref("files/screenshots", "Screenshots") }}.
