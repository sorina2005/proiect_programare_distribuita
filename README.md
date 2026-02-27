# Morse Master Station: Real-Time Signal Processing Suite

## Project Overview
**Morse Master Station** is a sophisticated desktop application designed for the bidirectional translation, transmission, and simulation of Morse code. Built with a focus on **concurrency management** and **user-centric design**, the system allows users to interact with Morse code through manual telegraphy, automated audio-visual signals, and real-time text conversion.



## Key Features
* **Bi-directional Translation Engine**: High-speed conversion between alphanumeric text and Morse code standards.
* **Manual Telegraph Key**: A simulated hardware key that utilizes timing-based logic to differentiate between dots (short press) and dashes (long press).
* **Multi-threaded Signal Transmission**: An integrated "Transmit" module that executes audio beeps (`winsound`) and synchronized visual flashes without interrupting the main UI thread.
* **Automatic Protocol Detection**: Real-time input analysis that automatically determines whether the user is typing standard text or Morse sequences.
* **Visual Signaling Unit**: A dedicated top-level window that provides high-intensity visual feedback (yellow for dots, red for dashes) for light-based communication.

## System Architecture
The project follows a modular design pattern, ensuring a clean separation between business logic and the presentation layer:

### 1. Logic Layer (`morse_logic.py`)
* **Data Mapping**: Implements high-performance dictionary lookups for character encoding and decoding.
* **Signal Generation**: Encapsulates the audio frequency and duration logic for the standard Morse timing protocol.
* **Input Sanitization**: Handles error cases such as invalid characters or empty inputs through robust exception management.

### 2. Presentation Layer (`MorseApp`)
* **Modern GUI Architecture**: Developed using **CustomTkinter**, utilizing a dark-themed, responsive grid layout for professional aesthetics.
* **Concurrency Management**: Uses the `threading` library to handle signal playback, ensuring the application remains responsive during long transmission sequences.
* **Dynamic Feedback**: Real-time UI updates provide immediate confirmation of manual telegraphy inputs.



## Technical Stack
* **Language**: Python 3.10+
* **GUI Framework**: `CustomTkinter` (Modernized Tkinter wrapper).
* **Signal Processing**: `Winsound` (Windows-specific audio API).
* **Concurrency**: `Threading` and `Time` modules for precise signal timing.

## Installation and Setup
1. **Clone the repository**:
   ```bash
   git clone [https://github.com/your-username/morse-master-station.git](https://github.com/your-username/morse-master-station.git)
