{#! sources: wiki:USB-and-Remote-Mode; src:src/application/usb_auto.cpp; src:include/openosc/usb/auto_policy.hpp; src:include/openosc/settings/preferences.hpp; locales/en.json !#}
The {{ board.label }} can be connected to a computer by its USB port. The USB port does two jobs: it carries power, and
it can carry data, so that a computer program can control the instrument and read its measurements. The **USB
controller** setting decides whether the data side is switched on, and when.

**You need:** the {{ board.label }}, a USB data cable, and a computer. Read the warning below before you connect the cable
to anything other than a computer.

::: {.callout .safety}
**The USB port is not isolated from the measurement inputs.** While the instrument is connected to a computer, the ground clips
of both probes are joined to the computer's USB ground. Measuring a circuit with another ground potential, such as
mains-powered equipment, a car or anything not floating, can short that potential through the instrument and the computer: it
can damage both and is dangerous. Unplugging the USB cable, running on battery or using a USB isolator only takes the
computer out of that path: the ground clips of both probes and the generator's ground stay joined to each other. None of
them shows that a circuit is separated from mains. If you do not know which point is the circuit's common, or do not know
that it is separated from mains, do not connect.

The same warning is in {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}, with the reasons.
:::

### The three choices

Open {{ menu("Settings", "Files & USB", "USB", "USB controller") }}. The row offers three choices:

| Choice | What it does | When to use it |
|------------|----------------------------------------------|----------------------------------------|
| **Enabled** | USB data is on, in the 200/100 performance profile. | The default. Use it when a program on the computer must reach the instrument. |
| **Disabled** | The application's USB data controller is off. The cable still connects power and ground, so Disabled does not isolate the instrument: the ground clips of both probes stay joined to the computer's USB ground. | When you want the USB data link off, for example to stop a program reaching the instrument. |
| **Auto** | The instrument switches the data controller on when a computer is there, and off when none is. | When you connect to a computer now and then and do not want the controller running in between. |

USB data works only in the **200/100** performance profile. {{ ref("scope-controls/performance", "Performance profiles") }}
describes the profiles.

### How Auto decides

Auto tries to connect at start-up, and again whenever USB power appears. The timings below are the ones the firmware
uses:

- If no computer answers within five seconds of the controller joining the bus, the controller turns itself off.
- While USB power stays present after a failed attempt, the controller retries after thirty seconds, then after sixty seconds,
  then every two minutes.
- Once a computer is found, Auto keeps the link on while USB power is present, including when the computer sleeps.
- When both the computer's activity and the USB power are gone for five seconds, the controller switches off.

::: {.callout .tip}
If a computer cannot see the instrument on Auto, choose **Enabled**. It keeps the data side on, and it is the simplest
choice for a computer that stays connected.
:::

The screen confirms each change with a short message: {{ says("USB controller enabled") }},
{{ says("USB controller off") }}, or {{ says("USB controller Auto") }}.

### Before an older firmware

Auto appeared in a later firmware. If you have been using Auto and want to load an older version, first choose
**Enabled** or **Disabled** and save it, so the older firmware starts with a choice it knows. The project's downgrade
notes give the full steps.

### What can go wrong

- **The computer does not see the instrument.** Check the cable carries data, not only power. Plug it straight into a port on
  the computer, because disconnects are known through USB hubs. Then, on Auto, choose Enabled.
- **The connection drops now and then.** Use a direct port, not a hub. On Auto, the controller can switch off when both the
  computer and the power are gone for five seconds; that is the intended behaviour, not a fault.
- **The screen says {{ says("Enable USB controller first") }} when you choose USB Remote.** The controller is Disabled, so
  there is no link to take control over. Choose **Enabled** in the USB controller row, then choose USB Remote again.
- **The screen says {{ says("USB Auto: no computer found") }} when you choose USB Remote.** The controller is on Auto and
  no computer is connected. Connect the computer, or choose **Enabled**.
- **You are about to measure a circuit that may not be floating.** This is the case of the warning above. Do not
  connect until you know the circuit's common and that the circuit is separated from mains: see
  {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}. Unplugging the cable does not tell you either.

::: {.callout .try}
Connect the instrument to a computer with the USB controller on Enabled. Check that the computer lists the instrument. Then set
the choice to Disabled, and check that the computer no longer lists it, while the instrument still charges. Set the choice back
to Enabled before you leave.
:::

For what a computer does once it is connected, see {{ ref("computer/remote", "Remote control") }}.
