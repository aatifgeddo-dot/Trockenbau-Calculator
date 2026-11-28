<img width="1254" height="1254" alt="1000049900" src="https://github.com/user-attachments/assets/8db159b9-f192-40f0-8d4b-a92f1ebfa79c" />

# Trockenbau-Calculator

English
Translate can make mistakes, so verify translations
# 🏗️ Drywall Calculator (Scalable Web Application)

![Version]( https://shields.io )
![License]( https://shields.io )
![Status]( https://shields.io )

A modern, modular, and scalable web application for precise material and quantity calculations in drywall construction. Developed for drywall contractors, site managers, tradespeople, and DIY enthusiasts.

---

## ✨ Current Features

* **Area Calculation:** Quick determination of wall and ceiling areas (in m²).
* **Material requirements calculation:**
* **Plasterboard (GKB / GKBI):** Calculation of the required number of boards (standard dimensions such as 2000×1250 mm or 2600×600 mm).
* **Substructure (metal profiles):** Determination of requirements for CW, UW, CD and UD profiles (in linear meters / pieces).
* **Fasteners & Accessories:** Automatic calculation of drywall screws, sealing tapes and filler.
* **Insulation material:** Calculation of mineral wool / glass wool according to area.
* **Waste Calculator:** Individually adjustable percentage value for material waste (Standard: 5% – 10%).
* **Responsive Design:** Optimized for direct use on the construction site (smartphone, tablet) as well as on the desktop PC.

---

## 🛠️ Technology Stack & Architecture

The project follows the principle of **Separation of Concerns** (separation of logic and presentation) to ensure easy maintenance and future expansion:

* **HTML5:** Semantic structuring of input forms and result lists.
* **CSS3:** Modern, responsive layout (Flexbox/Grid).
* **Vanilla JavaScript (ES6+):** Modular calculation logic. The mathematical formulas are separated from the DOM, so a later switch to frameworks (e.g., React, Vue.js) or integration with an API is easily possible.

---

## 🚀 Roadmap & Planned Expansions (Scalability)

The codebase is designed so that the following modules can be integrated step by step:

- [ ] **System selection according to DIN standards:** Support for single (W111) and double cladding (W112) as well as sound insulation and fire protection systems (F30 / F90).
- [ ] **Export function:** Generation of material lists as **PDF** or **CSV/Excel** for direct ordering from the building materials supplier.
- [ ] **Price Calculation:** Input option for individual prices to calculate the total costs (net/gross).
- [ ] **Offline capability (PWA):** Use as a Progressive Web App on construction sites without an internet connection.
- [ ] **Multilingualism (i18n):** Language switching (German, English, Arabic).

---

## 📂 Project structure

```text
Drywall Calculator/
├── index.html # Main page and user interface
├── css/
│ └── style.css # Styling and responsive design
├── js/
│ ├── calculator.js # Modular calculation logic (extensible)
│ ├── constants.js # Default values ​​& material factors (e.g. screws/m²)
│ └── ui.js # DOM manipulation and event listener
├── assets/ # Logos and graphics
├── LICENSE # GNU General Public License v2.0
└── README.md # Project documentation
```

---

## 💻 Installation & Local Use

No complex server is required for execution:

1. **Clone the repository:**
```bash
git clone https://github.com
```
2. **Switch to the project directory:**
```bash
cd Drywall Calculator
```
3. **Start the application:**
Open the `index.html` file directly in a modern web browser (Chrome, Firefox, Edge, Safari) or use a local development environment such as *VS Code Live Server*.

---

## 🤝 Contribute

Contributions, suggestions for improvement, and pull requests are very welcome! If you would like to add new calculation modules (e.g., for pitched roofs or cladding):

1. Create a **fork** of the repository.
2. Create a new feature branch (`git checkout -b feature/Dachschraege-Rechner`).
3. Commit your changes (`git commit -m 'added calculation for roof slopes'`).
4. Push the branch (`git push origin feature/Dachschraege-Rechner`).
5. Open a **Pull Request**.

---

## 📄 License

This project is licensed under the **GNU General Public License v2.0 (GPL-2.0)** – see the [LICENSE](LICENSE) file for further details.
## Technische  Hinweis (Entwicklung)

<li>Hauptdatei:index.html</li>
</fooer>
<p>© 2026 TROCKENBAU CALCULATOR Alle Rechte Vorbehalten.</p>
<p>
<a href="impressum.html">Impressum</a>
<a href="datenschutz.html">Datenschutzerklärung</a>
</p>
</footer>

- **Status & Technologien:** Aktuell in Entwicklung (HTML5/CSS3/Vanilla JavaScript ES6+) - Fokus auf Responsives Webdesign für mobile Endgeräte
- **Hinweis zur Nutzung:** Dieses Repository dient ausschleßlichals Lern- und Entwicklungsprojekt: alle Inhalte sind vorläufig.

      GitHub | Impressum | Datenschutz


