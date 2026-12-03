{#! sources: zoyi:Main Interface (PDF p. 7); zoyi:Safety Instructions (PDF pp. 5-6); zoyi:Oscilloscope Mode Main Interface (PDF pp. 8-10); zoyi:Signal Generator Operation Guide (PDF pp. 24-25); zoyi:Multimeter Input Terminal (PDF p. 28); zoyi:Measuring AC and DC Current (PDF p. 29); zoyi:Battery Charging (PDF p. 33); src:include/openosc/measurement/dmm/terminals.hpp; wiki:Multimeter; wiki:USB-and-Remote-Mode; wiki:Home (caution); board:markings (the cover of the generator and USB ports) !#}
A **jack** is a socket in the case. A lead or a probe plugs into it. Which jack you use depends on what
you are measuring. A lead in the wrong jack gives a wrong reading. With the current jacks it can also
damage the instrument and endanger you. Read {{ ref("safety/current-jacks", "The current jacks") }}
before you put a lead in one. Read {{ ref("safety", "Stay safe") }} before you connect anything to a
circuit.

{% if board.id == "zt706s" %}
On the ZT-706S, the two oscilloscope jacks are at the top of the case: CH2 at the top left and CH1 at the
top right. The USB port and the signal generator output port are on the right side. The multimeter jacks
are along the bottom, from left to right: 10A, mA, COM and VΩHz.
{% endif %}

### The oscilloscope inputs: CH1 and CH2

**CH1** and **CH2** are the two oscilloscope inputs. Each one takes a probe. Each shows its signal as a
trace on the screen: CH1 in yellow, CH2 in blue.

The two channels share one ground line, so the ground clips of both probes must go to the same point of
the circuit.

::: {.callout .safety}
When connecting the USB cable for charging, it is prohibited for the ground wire of the probe to touch
high voltage, as this may result in damage to the product or pose a risk of injury.
:::

### The multimeter jacks

The multimeter has its own jacks. The black lead always goes in **COM**. The red lead goes in one of
the others, depending on what you measure.

| Jack | Lead | Used for |
| --- | --- | --- |
| **COM** | Black | Every measurement. It is the return path for the current. |
| **VΩHz** | Red | Voltage, resistance, capacitance, frequency, continuity and diode. A thermocouple also goes here, with COM. |
| **mA** | Red | Small currents. |
| **10A** | Red | Large currents. |

::: {.callout .safety}
Never apply a voltage while a lead is in a current jack. The manufacturer strictly prohibits it. Use the
current jacks only for current, and only within the ratings in
{{ ref("safety/limits", "What the inputs can take") }}.
:::

The rule for moving the red lead back to V is in {{ ref("safety/current-jacks", "The current jacks") }}.

{% if board.id == "zt706s" %}
The manufacturer's manual says: "Do not touch unused input ports when the product is connected to the
circuit under test. Disconnect the test probes and the circuit before changing the test range."
{% endif %}

### The signal generator output

The generator sends its signal out of the **Signal Generator Output Port**. You plug a lead in there to
feed the signal into something else.
{% if board.markings.generator is defined %}
On the {{ board.label }} it is under the rubber cover on the right side, beside the USB port. The cover
is marked **{{ board.markings.generator }}** and **USB**.
{% endif %}

::: {.callout .safety}
Do not apply any external voltage to the signal generator output port. The caution is in
{{ ref("safety/limits", "What the inputs can take") }}.
:::

The oscilloscope inputs and the signal generator output port share a common ground. Pay attention to polarity when
you use both at once.

### The USB port

The **USB port** charges the battery, and it connects the instrument to a computer. The computer
connection needs a USB data cable.

::: {.callout .safety}
The USB port is {{ ref("safety/usb-not-isolated", "not isolated") }} from the measurement inputs. While the instrument is connected to a computer,
the probe ground and the inputs are tied to the computer's USB ground. Measuring a circuit with another
ground potential, such as mains-powered equipment, a car or anything not floating, can short that
potential through the instrument and the computer: it can damage both and is dangerous. For such
measurements, unplug the USB cable and run on battery, or use a USB isolator. Never measure mains
voltages with the USB cable connected.
:::
