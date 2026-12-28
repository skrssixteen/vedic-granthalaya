# ☸︎ Vedic Granthalaya (वैदिक ग्रन्थालय)

**Live Audio-Visual Library:** [https://skrssixteen.github.io/vedic-granthalaya/](https://skrssixteen.github.io/vedic-granthalaya/)

A unified, open-source, audio-visual Sanskrit scripture library uniting the **Bhagavad Gita**, **108 Upanishads**, and all **Four Vedas** (**29,363 verses & mantras**) in one repository—complete with a synthesized **Sacred Tanpura drone**, **live waveform visualizer**, **Web Speech recitation**, **9 Indian script transliterations**, **32-language Crux & live translation** (22 Scheduled Indian Languages + 10 Major World Languages), an interactive **JSON Playground**, and a zero-dependency **Python 3 CLI**.

## Collections Included (29,363 Records)

| Collection | Sanskrit | Structure | Records | JSON Dataset |
| :--- | :--- | :--- | ---: | :--- |
| **Bhagavad Gita** | श्रीमद्भगवद्गीता | 18 Chapters | 700 | `data/gita.json` |
| **108 Upanishads** | उपनिषदः | 108 Works (Muktika Canon) | 8,328 | `data/upanishads.json` |
| **Rigveda** | ऋग्वेदः | 10 Mandalas · 1,028 Suktas | 10,552 | `data/rigveda.json` |
| **Yajurveda** | यजुर्वेदः | 40 Adhyayas (Madhyandina) | 1,975 | `data/yajurveda.json` |
| **Samaveda** | सामवेदः | 2 Archikas (Kauthuma) | 1,875 | `data/samaveda.json` |
| **Atharvaveda** | अथर्ववेदः | 20 Kandas · 731 Suktas (Shaunaka) | 5,933 | `data/atharvaveda.json` |

## Features
- **Audio-Visual Studio:** Real-time Web Audio API Tanpura drone (`Sa–Pa–Sa` with adjustable Shruti pitch & volume), live Canvas acoustic resonance visualizer, and Web Speech recitation per verse or full page.
- **9 Indian Scripts + IAST:** Instant offline transliteration across Devanagari (Accented & Plain), Bengali/Assamese, Gujarati, Gurmukhi, Odia, Tamil, Telugu, Kannada, and Malayalam.
- **32 Languages:** All **22 Constitutional Indian Languages** + **10 Major World Languages** for the distilled Crux and one-click verse translation.
- **Unified Python CLI (`scripts/granthalaya_cli.py`):**
  ```bash
  python3 scripts/granthalaya_cli.py read gita 2.47 --script tamil
  python3 scripts/granthalaya_cli.py read rigveda 3.62.10 --script devanagari
  python3 scripts/granthalaya_cli.py crux --lang hi
  python3 scripts/granthalaya_cli.py search "dharma" --col all
  ```

## Attribution & License
- **Bhagavad Gita** text sourced from [deepakrakshit/bhagavad-gita-dataset](https://github.com/deepakrakshit/bhagavad-gita-dataset) (MIT License).
- **108 Upanishads & Four Vedas** texts sourced from the [vedicscriptures](https://github.com/vedicscriptures) open-source datasets (GNU GPL v3.0).
- Distributed under the **GNU General Public License v3.0** (see `LICENSE`).
