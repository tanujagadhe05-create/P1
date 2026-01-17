# 🎨 Visual Design & User Interface Guide

## Color Palette

### Primary Colors
```
Primary Blue:     #007bff (Main CTA buttons, links, accents)
Secondary Purple: #6c63ff (Gradients, backgrounds)
Success Green:    #28a745 (Approve, confirm, in-stock)
Warning Yellow:   #ffc107 (Alerts, Rx required badge)
Danger Red:       #dc3545 (Reject, cancel, out of stock)
```

### Neutral Colors
```
Dark Grey:    #333333 (Text, headings)
Light Grey:   #f8f9fa (Backgrounds, sections)
Border:       #dddddd (Dividers)
Shadow:       rgba(0,0,0,0.1-0.15) (Depth)
```

### Gradients Used
```
Hero Gradient:     linear-gradient(135deg, #667eea 0%, #764ba2 100%)
Card Gradient:     linear-gradient(135deg, #667eea 0%, #764ba2 100%)
Button Gradient:   Solid colors with hover transforms
```

---

## Typography

### Font Family
```css
Font Stack: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif
```

### Font Sizes
```
Headings (h1):     48px (Desktop), 32px (Tablet), 24px (Mobile)
Headings (h2):     36px (Desktop), 28px (Tablet), 24px (Mobile)
Headings (h3):     28px (Desktop), 20px (Tablet), 18px (Mobile)
Body:              16px (Desktop), 14px (Tablet), 14px (Mobile)
Small:             12px (Desktop), 11px (Tablet), 10px (Mobile)
```

### Font Weights
```
Regular:  400 (Body text)
Medium:   500 (Labels, buttons)
Bold:     600 (Headings, important text)
```

---

## Spacing System

### Margins & Padding
```
Extra Small (xs): 5px   (Card internal spacing)
Small (sm):       10px  (Button padding)
Medium (md):      15px  (Card padding)
Large (lg):       20px  (Section padding)
Extra Large (xl): 30px  (Hero section padding)
Huge (2xl):       50px  (Section margins)
```

### Gap Between Elements
```
Buttons/inputs:  8-10px
Cards:          15-20px
Sections:       30-60px
```

---

## Components

### Buttons

#### Primary Button (CTA)
```css
Background:   #007bff
Color:        White
Padding:      10px 20px
Border:       None
Border-Radius: 8px
Hover:        Background #0056b3, Transform translateY(-2px)
Active:       Transform translateY(0)
Disabled:     Background #ccc, Opacity 0.6
```

#### Secondary Button
```css
Background:   #6c63ff (or transparent)
Color:        White
Border:       2px solid white
Padding:      10px 20px
Border-Radius: 8px
Hover:        Background transparent
```

#### Small Button
```css
Padding:      6px 12px
Font-Size:    12px
```

### Cards

#### Medicine Card
```css
Background:       White
Border-Radius:    8px
Padding:          15px
Box-Shadow:       0 4px 8px rgba(0,0,0,0.12)
Hover:
  - Transform:    translateY(-8px)
  - Box-Shadow:   0 8px 16px rgba(0,0,0,0.15)
  - Border:       1px solid #007bff
Animation:        fadeIn 0.6s ease
```

#### Feature Card
```css
Background:       #f8f9fa
Padding:          30px
Border:           2px solid transparent
Border-Radius:    8px
Hover:
  - Border-Color: #007bff
  - Transform:    translateY(-10px)
  - Background:   White
  - Box-Shadow:   0 8px 16px rgba(0,0,0,0.15)
Icon-Size:        48px
Icon-Color:       #007bff
```

### Forms

#### Input Fields
```css
Padding:          12px
Border:           2px solid #ddd
Border-Radius:    8px
Font-Size:        14px
Focus:
  - Border-Color: #007bff
  - Box-Shadow:   0 0 0 3px rgba(0,123,255,0.1)
  - Outline:      None
```

#### Select Dropdowns
```css
Padding:          8px 12px
Border:           1px solid #ddd
Border-Radius:    4px
Cursor:           Pointer
Focus:
  - Border-Color: #007bff
  - Box-Shadow:   0 0 0 3px rgba(0,123,255,0.1)
```

### Badges & Status Indicators

#### Stock Status - In Stock
```css
Background:   #d4edda (Light green)
Color:        #155724 (Dark green)
Padding:      4px 8px
Border-Radius: 20px
Font-Size:    12px
Font-Weight:  Bold
```

#### Stock Status - Out of Stock
```css
Background:   #f8d7da (Light red)
Color:        #721c24 (Dark red)
Padding:      4px 8px
Border-Radius: 20px
Font-Size:    12px
Font-Weight:  Bold
```

#### Prescription Badge
```css
Background:   #ffc107 (Yellow)
Color:        White
Padding:      3px 6px
Border-Radius: 4px
Font-Size:    11px
Font-Weight:  Bold
```

#### Order Status Badges
```css
Pending:      #ffc107 (Yellow)
Confirmed:    #17a2b8 (Cyan)
Packed:       #6c63ff (Purple)
In Transit:   #ff6b6b (Red)
Delivered:    #28a745 (Green)
Cancelled:    #6c757d (Grey)
```

---

## Layout Grid System

### Desktop (1024px+)
```
Max Width: 1400px
Medicines Grid: repeat(auto-fill, minmax(280px, 1fr))
Features Grid:  repeat(4, 1fr)
Contact Grid:   repeat(3, 1fr)
```

### Tablet (768px - 1023px)
```
Max Width: 100%
Medicines Grid: repeat(auto-fill, minmax(240px, 1fr))
Features Grid:  repeat(2, 1fr)
Contact Grid:   repeat(2, 1fr)
Sidebar Grid:   1fr (single column)
```

### Mobile (480px - 767px)
```
Max Width: 100%
Medicines Grid: repeat(auto-fill, minmax(180px, 1fr))
Features Grid:  1fr (single column)
Contact Grid:   1fr (single column)
Padding:        15px
```

### Small Mobile (<480px)
```
Max Width: 100%
Medicines Grid: repeat(auto-fill, minmax(140px, 1fr))
All Grids:      1fr (single column)
Padding:        10px
Font-Size:      14px
Button Height:  44px (touch-friendly)
```

---

## Animations & Transitions

### Fade In
```css
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
Duration: 0.6s
Easing:   ease
```

### Slide In
```css
@keyframes slideIn {
    from {
        transform: translateX(100%);
        opacity: 0;
    }
    to {
        transform: translateX(0);
        opacity: 1;
    }
}
Duration: 0.3s
Easing:   ease
```

### Pulse
```css
@keyframes pulse {
    0% {
        box-shadow: 0 0 0 0 rgba(0,123,255,0.7);
    }
    70% {
        box-shadow: 0 0 0 10px rgba(0,123,255,0);
    }
    100% {
        box-shadow: 0 0 0 0 rgba(0,123,255,0);
    }
}
Duration: 2s
Easing:   ease
```

### Bounce
```css
@keyframes bounce {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-5px);
    }
}
Duration: 2s
Easing:   infinite
```

### Hover Transition
```css
Transition: all 0.3s ease
Transform:  translateY(-2px) or scale(1.05)
```

---

## Shadow System

### Small Shadow (Cards)
```css
box-shadow: 0 2px 4px rgba(0,0,0,0.08);
```

### Medium Shadow (Default)
```css
box-shadow: 0 4px 8px rgba(0,0,0,0.12);
```

### Large Shadow (Hover)
```css
box-shadow: 0 8px 16px rgba(0,0,0,0.15);
```

### Large Shadow (Modals, Navbar)
```css
box-shadow: 0 8px 16px rgba(0,0,0,0.15);
```

---

## Navigation Bar Design

### Desktop Version
```
Layout:        Flex, space-between
Background:    Gradient (#667eea to #764ba2)
Padding:       1rem
Max-Width:     1400px

Logo:
  - Size:      24px
  - Color:     White
  - Gap:       10px

Menu:
  - Gap:       30px
  - Color:     White
  - Link Size: 14px (bold)
  - Hover:     Opacity 0.8 + underline animation

Underline:
  - Height:    2px
  - Color:     White
  - Animation: Width 0 → 100%
```

### Mobile Version
```
Layout:        Column/Flex-wrap
Stack Items:   Vertically
Gap:           8-10px
Padding:       15px
Font-Size:     12px
Nav Menu:      Horizontal scrollable
```

---

## Modal/Popup Design

```css
Overlay:
  - Background:  rgba(0,0,0,0.7)
  - Full Screen: 100vw, 100vh
  - Z-Index:     1000

Modal Box:
  - Background:     White
  - Padding:        30px
  - Max-Width:      600px
  - Width:          90% (mobile)
  - Border-Radius:  8px
  - Animation:      fadeIn 0.3s ease
  - Max-Height:     90vh
  - Overflow-Y:     auto

Close Button:
  - Position:       Absolute (top-right)
  - Size:           28px
  - Color:          #999
  - Hover:          Rotate 90deg + Dark color
  - Cursor:         Pointer
```

---

## Responsive Breakpoints Summary

| Device | Width | Grid | Font | Padding |
|--------|-------|------|------|---------|
| Desktop | 1024px+ | Multi | 16px | 20px |
| Tablet | 768-1023px | 2-col | 15px | 15px |
| Mobile | 480-767px | Single | 14px | 10px |
| Mini | <480px | Single | 14px | 10px |

---

## Accessibility Features

### Color Contrast
```
Text on Light:     #333 (Dark grey)
Text on Dark:      White
Heading on Color:  White with text-shadow
Link Color:        #007bff (Blue)
Link Hover:        #0056b3 (Darker blue)
```

### Touch Targets
```
Minimum Size:      44px × 44px (Mobile)
Ideal Size:        48px × 48px
Padding:           8-12px around content
```

### Focus States
```
Outline:           2-3px solid color
Outline Offset:    2px
Color:             Blue (#007bff)
Animation:         Slight glow effect
```

---

## Icon Usage

### Icon Sizes
```
Small (Navigation):   16-20px
Medium (Buttons):     20-24px
Large (Features):     32-48px
Hero:                 48-64px
```

### Icon Library
Using: **Font Awesome 6.0**
```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
```

### Common Icons
```
Pills:          fas fa-pills
Shopping Cart:  fas fa-shopping-cart
Eye (View):     fas fa-eye
Check:          fas fa-check
Times (Close):  fas fa-times
Truck:          fas fa-truck
Box:            fas fa-box
Warehouse:      fas fa-warehouse
Bell (Alert):   fas fa-bell
Map:            fas fa-map
Phone:          fas fa-phone
Email:          fas fa-envelope
Location:       fas fa-map-marker-alt
Hospital:       fas fa-hospital-user
User:           fas fa-user
Search:         fas fa-search
Sync (Refill):  fas fa-sync
Edit:           fas fa-edit
Delete:         fas fa-trash
Rocket:         fas fa-rocket
Shield:         fas fa-shield-alt
Headset:        fas fa-headset
Lock:           fas fa-lock
```

---

## Dark Mode (Optional Implementation)

```css
:root[data-theme="dark"] {
    --primary-color: #0066ff;
    --dark-color: #ffffff;
    --light-color: #1a1a1a;
    --border: #333;
}
```

Toggle Script:
```javascript
function toggleDarkMode() {
    const html = document.documentElement;
    if (html.getAttribute('data-theme') === 'dark') {
        html.removeAttribute('data-theme');
    } else {
        html.setAttribute('data-theme', 'dark');
    }
}
```

---

## Print Styles

```css
@media print {
    body {
        font-size: 12pt;
        color: black;
        background: white;
    }
    
    .navbar, .footer, .btn {
        display: none;
    }
    
    .medicine-card {
        page-break-inside: avoid;
    }
}
```

---

**Design System Version**: 1.0  
**Last Updated**: January 2026  
**Framework**: CSS3 + Responsive Design
