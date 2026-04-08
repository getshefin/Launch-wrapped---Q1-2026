# Design System Document: Quarterly Wrap Experience

## 1. Overview & Creative North Star

### The Creative North Star: "The Neon Editorial"
This design system is a high-contrast intersection of professional SaaS precision and celebratory, high-energy storytelling. We are moving away from the standard "dashboard" look and toward a **Digital Editorial** experience. This means the interface should feel less like a tool and more like a premium, interactive magazine.

To break the "template" look, designers must employ **Intentional Asymmetry**. Large-scale typography should overlap container boundaries, and 3D assets (as seen in the "Wrapped" inspiration) should break the grid to create a sense of tactile depth. This is not just a landing page; it is a curated journey through Appmaker’s quarterly wins.

---

## 2. Colors

The palette is anchored in a deep, nocturnal base (`#0e0e0e`) to allow neon accents to vibrate.

*   **Primary (`#aaffdc` / Cyan):** Used for technical highlights and primary calls to action.
*   **Secondary (`#d0f050` / Yellow):** Used for "shout-out" headings and celebratory high-energy moments.
*   **Tertiary (`#cca8ff` / Purple):** Used for secondary storytelling elements and decorative gradients.

### The "No-Line" Rule
Standard 1px borders are strictly prohibited for defining sections. Content blocks must be distinguished through **Surface Hierarchy** alone.
*   Use `surface-container-low` for large section backgrounds.
*   Use `surface-container` for card elements.
*   The transition from `#0e0e0e` to `#1a1919` is sufficient for the eye to perceive a boundary without the "boxed-in" feel of a stroke.

### The "Glass & Gradient" Rule
To bridge the gap between "Professional SaaS" and "High-Energy Wrapped," use Glassmorphism for floating UI elements. Utilize semi-transparent versions of `surface` with a `backdrop-blur` of 12px–20px. 
*   **Signature Textures:** Main CTAs should not be flat. Apply a subtle linear gradient from `primary` (#aaffdc) to `primary-container` (#00fdc1) at a 135-degree angle to add "visual soul."

---

## 3. Typography

The system utilizes a three-font strategy to balance authority with energy.

*   **Display & Headlines (Plus Jakarta Sans):** Our "Hero" font. Use `display-lg` (3.5rem) for massive quarterly numbers and `headline-lg` (2rem) for section titles. The tight tracking and bold weights convey the high-energy "Wrapped" vibe.
*   **Titles & Body (Inter):** The "Workhorse" font. Inter provides the professional SaaS grounding required for technical descriptions. Use `title-lg` for card headers to ensure readability.
*   **Labels (Manrope):** The "Utility" font. Used for small metadata, badges, and overlines (e.g., `label-md`).

**Hierarchy Strategy:** Use `secondary` (Yellow) for the most aggressive headlines and `on_surface_variant` (muted grey) for secondary body text to create a dramatic tonal range.

---

## 4. Elevation & Depth

We define hierarchy through **Tonal Layering** rather than structural lines or heavy shadows.

*   **The Layering Principle:** Stack surfaces like physical sheets. A `surface-container-highest` card should sit atop a `surface-container-low` section. This creates a natural, soft lift.
*   **Ambient Shadows:** For floating elements, use extra-diffused shadows. 
    *   *Spec:* `0px 20px 40px rgba(0, 0, 0, 0.4)`. The shadow should never be pure black; it should feel like a deep tint of the background.
*   **The "Ghost Border" Fallback:** If a container requires more definition (e.g., on very busy backgrounds), use the `outline-variant` token at **15% opacity**. This creates a "barely-there" edge that maintains the premium feel.
*   **Glassmorphism:** Use `surface_variant` at 60% opacity with a blur effect for mobile-style navigation bars or "floating" stats cards.

---

## 5. Components

### Buttons
*   **Primary:** Gradient (`primary` to `primary_container`), `roundness-full`, `title-sm` (Inter Semi-Bold).
*   **Secondary:** `ghost-border` (outline-variant at 20%), `on_surface` text, `roundness-full`.
*   **Interaction:** On hover, primary buttons should have a soft glow (box-shadow) using the `primary` color at 30% opacity.

### Cards (The "Wrapped" Storyteller)
*   **Construction:** Use `surface-container` background.
*   **Rule:** Forbid divider lines. Use `spacing-lg` (1.5rem) to separate content vertically.
*   **Visuals:** Incorporate 3D elements or high-resolution icons that "break" the top edge of the card for an editorial look.

### Chips & Badges
*   **Celebratory Chips:** Use `secondary_container` with `on_secondary_container` text. These should be `roundness-sm` to feel modern and "techy."

### Input Fields
*   **Style:** Minimalist. `surface_container_lowest` background with a `ghost-border`. 
*   **Focus State:** The border transitions to 100% opacity `primary` with a subtle outer glow.

---

## 6. Do's and Don'ts

### Do
*   **DO** use massive typography scales. If a number is important (e.g., "500+ Apps Built"), let it take up 50% of the screen width.
*   **DO** overlap elements. Let a 3D asset sit halfway between two sections to create flow.
*   **DO** use neon accents sparingly. They are for emphasis, not for every paragraph.

### Don'ts
*   **DON'T** use 1px solid borders to separate sections. It kills the "Wrapped" energy and makes it feel like a spreadsheet.
*   **DON'T** use pure black shadows. They look "dirty" on deep dark backgrounds.
*   **DON'T** use standard grid layouts for every section. Experiment with "broken" grids where text is left-aligned and images are offset to the right.
*   **DON'T** clutter the UI. Use the Spacing Scale to provide extreme "breathing room," especially around big headlines.