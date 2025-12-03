# Inman Family Heritage Website

A Flask-based web application showcasing the Inman family coat of arms and interactive genealogy tree.

## Features

- 🛡️ **Coat of Arms Display** - Beautiful presentation of the Inman family heraldic shield
- 🌳 **Interactive Family Tree** - Edit and visualize your family genealogy using Mermaid diagrams
- 💾 **Auto-Save** - Your family tree edits are automatically saved in your browser
- 📱 **Responsive Design** - Works seamlessly on desktop, tablet, and mobile devices
- 🎨 **Classic Styling** - Elegant, heritage-themed design

## Project Structure

```
inman_site/
│
├── app.py                   # Flask application
├── requirements.txt         # Python dependencies
├── Procfile                # Render deployment config
├── README.md               # This file
├── .gitignore              # Git ignore rules
│
├── static/
│   └── inman_arms.png      # Coat of arms image
│
└── templates/
    ├── base.html           # Base template (DRY navigation & styling)
    ├── index.html          # Home page
    └── tree.html           # Family tree page
```

## Local Development Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd inman_site
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Add your coat of arms image:**
   - Place your `inman_arms.png` file in the `static/` folder
   - Recommended size: 700-1000px width for best quality

6. **Run the application:**
   ```bash
   python app.py
   ```

7. **Open your browser and visit:**
   ```
   http://localhost:5050
   ```

## Deployment to Render

### Prerequisites

- GitHub account
- Render account (free tier available at https://render.com)

### Steps

1. **Initialize Git repository (if not already done):**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Inman Family Heritage site"
   ```

2. **Push to GitHub:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/inman-heritage.git
   git branch -M main
   git push -u origin main
   ```

3. **Deploy on Render:**
   - Log in to https://render.com
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name:** inman-heritage (or your choice)
     - **Environment:** Python 3
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** Render auto-detects from Procfile
   - Click "Create Web Service"

4. **Your site will be live at:**
   ```
   https://inman-heritage.onrender.com
   ```
   (or your chosen name)

## Customization

### Updating the Family Tree

1. Navigate to the "Family Tree" page
2. Edit the Mermaid code in the text area
3. Click "Update Diagram" to see your changes
4. Your edits are automatically saved in your browser

### Mermaid Syntax Resources

- [Mermaid Flowchart Documentation](https://mermaid.js.org/syntax/flowchart.html)
- [Mermaid Live Editor](https://mermaid.live/) - Test your diagrams online

### Example Mermaid Code

```mermaid
graph TD
    A["Inman Lineage"] --> B["Willelmus Inman (b.1445)"]
    B --> C["Thomas William Inman (1465–1564)"]
    C --> D["William Inman (b.1527)"]
    D --> E["John Inman (1550–1620)"]
    E --> F["Robert Inman (1575–1645)"]
```

## Environment Variables

For production deployment, set these environment variables:

- `SECRET_KEY` - Flask secret key (generate a random string)
- `FLASK_ENV` - Set to `production` for production deployments

## Technologies Used

- **Backend:** Flask 3.0.0
- **Frontend:** HTML5, CSS3, JavaScript
- **Diagrams:** Mermaid.js
- **Deployment:** Gunicorn, Render
- **Storage:** Browser localStorage for user preferences

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## License

© 2024 Inman Family Heritage. All rights reserved.

## Support

For issues or questions, please open an issue on the GitHub repository.

---

**Preserving our legacy for future generations** 🛡️
