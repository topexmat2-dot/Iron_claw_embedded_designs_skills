Skill Description
The Embedded Systems Project Generator serves as an offline architectural and development blueprint tool for building hardware prototypes. This skill functions as a local database engine that maps specific project keys into structural system design requirements. It dynamically generates comprehensive hardware bills of materials, point-to-point pin routing topologies, and functional microcontroller runtime environment firmware. It bridges the gap between hardware conceptualization and physical execution by handling system constraints automatically.

Advantages

Complete Offline Functionality: Operates completely locally without requiring external API calls, token authentication, or internet access, ensuring zero latency and 100% data privacy.

Standardized Microcontroller Firmware: Outputs production-ready, cleanly commented C++ Arduino source code adhering to structural setup and loop paradigms, reducing deployment debugging time.

Integrated Pin Topology: Minimizes hardware frying risks by offering clear, deterministic point-to-point pinout guides with integrated notes on external electrical components like pull-up resistors.

Cost and Inventory Predictability: Delivers accurate unit cost analysis and total financial estimates for components from the integrated database to assist in budgeting prior to procurement.

Scalable Templates: Designed with decoupled code structures and JSON configurations, allowing developers to easily expand the template library with custom components and microcontrollers.

How to Use It

Discovery Phase: Open your local terminal, navigate to the repository directory, and list all available projects within the tool's template catalog by running the 'list' command.

Code Generation Phase: Execute the main Python script alongside your desired project key string arguments to output the complete documentation stack directly into your terminal.

Persistence Phase: Pass the secondary operational flag '--save' to the execution command to instruct the script's IO engine to compile and write the data directly to a physical plaintext file on your storage system.

Deployment Phase: Open your local Arduino IDE, copy the generated firmware source block directly into the editor, resolve your specific target project library headers via the built-in Library Manager, and compile the code to flash it to your microprocessing unit.

What It Does
Equipment List: Every component with voltage, interface, and estimated cost
Wiring Guide: Step-by-step connection instructions for each pin
Complete Code: Full Arduino sketch ready to copy into Arduino IDE
Troubleshooting: Common problems and how to fix them
