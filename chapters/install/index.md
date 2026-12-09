{#! sources: README.md (How it works, Installation, Going back); wiki:Installation !#}
OpenOSC replaces the program your {{ board.label }} came with. It goes on in two steps: first a small
program called **Recovery**, then the firmware itself, which Recovery installs for you. The OpenOSC
documentation says you can go back to the manufacturer's firmware afterwards, because OpenOSC never
changes the part of the instrument that installs it.
{{ ref("install/back-to-stock", "Going back to the factory firmware") }} says how.

The two steps look alike, but they use different keys, files and folders:

| | Step 1: Recovery | Step 2: firmware |
|:--|:----|:----|
| Switch on holding | {{ key("F1") }} | {{ key("F2") }}; the first time, Recovery opens by itself |
| Who gives you the drive | the factory's update mode, {{ says("USB: Disk Driver") }} | OpenOSC Recovery |
| The file you copy | the `.ZTK` | the `.OSC` |
| Copy it into | the `firmware` folder | `/openosc/UPDATE/` |

Read {{ ref("install/before", "Before you start") }} first. If your instrument already runs OpenOSC,
you want {{ ref("install/updating", "Updating later") }} instead.
