<div align="center">
  <a href="https://dipaloke-dutta.github.io/dino-valley/">
    <img src="assets/valley.svg" width="100%" alt="Dino Valley Animated Banner" />
  </a>

  <h1>🦖 Dino Valley</h1>
  <p>
    <strong>An interactive Cretaceous ecosystem &amp; procedural SVG generator for GitHub profiles.</strong>
  </p>

  <p>
    <a href="https://dipaloke-dutta.github.io/dino-valley/">
      <img src="https://img.shields.io/badge/Live_Demo-Launch_Ecosystem-50fa7b?style=for-the-badge&logo=googlechrome&logoColor=191a24" alt="Live Demo" />
    </a>
    <img src="https://img.shields.io/badge/Dependencies-Zero-8be9fd?style=for-the-badge" alt="Zero Dependencies" />
    <img src="https://img.shields.io/badge/License-MIT-bd93f9?style=for-the-badge" alt="MIT License" />
  </p>
</div>

---

## ✨ Overview

**Dino Valley** combines two engines in one zero-dependency codebase:
1. **Interactive HTML5 Canvas Ecosystem (`index.html`):** A 60 FPS procedural simulation featuring 7 anatomical dinosaur species, multi-joint inverse-kinematics gaits, drag-and-drop combat, species-specific egg incubation, and synthesized Web Audio sound effects.
2. **GitHub Profile SVG Generator (`scripts/generate_dinos.py`):** A pure-Python script driven by GitHub Actions that renders a self-contained SMIL-animated `.svg` banner scaled dynamically to your GitHub activity.

---

## 🎮 Interactive Simulation Features

| Mechanic | How It Works |
| :--- | :--- |
| **7 Anatomical Species** | **T-Rex**, **Velociraptor**, **Triceratops**, **Brachiosaurus**, **Stegosaurus**, **Ankylosaurus**, and **Spinosaurus**, each rendered with dorsal-to-ventral shading and procedural limb kinematics. |
| **Drag-to-Fight & Duel Arena** | Dinosaurs coexist peacefully until you intervene—drag any adult dinosaur into the air and drop it onto another to trigger a battle with 21 unique fighting moves, hit-stop frames, and floating HP bars. |
| **Egg & Growth Lifecycle** | Defeated dinosaurs respawn as visually distinct species eggs. Click eggs to rattle and accelerate incubation; hatchlings emerge at `0.38x` scale and grow organically into adults while adults steer clear of nests. |
| **Living Environment** | Parallax stratovolcano with rising embers, reflective watering hole with ripple physics, wind-reactive ferns, off-screen roaming, and Boids-inspired horizontal separation forces. |
| **Procedural Web Audio** | Synthesizes roars, footsteps, impact thuds, and egg rattles in real time using the browser's `AudioContext`—no external `.mp3` or `.wav` assets required. |

---

## 🚀 Add Dino Valley to Your GitHub Profile

1. **Fork** this repository.
2. Open **Settings → Actions → General**, scroll to **Workflow permissions**, select **Read and write permissions**, and click **Save**.
3. Go to the **Actions** tab, select **Regenerate Dino Valley SVG**, and click **Run workflow**.
4. Embed the generated banner in your profile's `README.md`:

```html
<div align="center">
  <a href="[https://dipaloke-dutta.github.io/dino-valley/](https://dipaloke-dutta.github.io/dino-valley/)">
    <img src="[https://raw.githubusercontent.com/](https://raw.githubusercontent.com/)<YOUR-USERNAME>/dino-valley/main/assets/valley.svg" width="100%" alt="My Dino Valley" />
  </a>
</div>
```

---

## 🛠️ Local Development

```bash
git clone [https://github.com/Dipaloke-Dutta/dino-valley.git](https://github.com/Dipaloke-Dutta/dino-valley.git)
cd dino-valley

# Generate the static animated SVG locally
python scripts/generate_dinos.py

# Serve the interactive Canvas simulation locally
python -m http.server 8000
```