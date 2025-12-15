# Custom CSS Styling

## Location
All custom CSS files are in the `static/css/` directory.

## Main Stylesheet
- `style.css` - Contains all custom styling for the blog site

## How to Customize

### Colors
Edit the CSS variables at the top of `style.css`:
```css
:root {
    --primary-color: #0d6efd;
    --secondary-color: #6c757d;
    /* Change these values to customize colors */
}
```

### Gradients
Modify the gradient variables:
```css
--gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Shadows
Adjust shadow effects:
```css
--shadow-sm: 0 2px 4px rgba(0,0,0,0.1);
--shadow-md: 0 4px 6px rgba(0,0,0,0.1);
--shadow-lg: 0 10px 25px rgba(0,0,0,0.15);
```

### Border Radius
Change rounded corners:
```css
--border-radius: 12px;
```

## Adding New Styles

1. Open `static/css/style.css`
2. Add your custom CSS rules
3. Save the file
4. Refresh your browser (hard refresh: Ctrl+F5)

## Tips

- Use CSS variables (--variable-name) for easy theming
- Test on different screen sizes (responsive design)
- Keep styles organized with comments
- Use browser DevTools (F12) to test changes live





