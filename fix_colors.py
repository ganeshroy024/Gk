import re

# Read the HTML file
with open('/projects/sandbox/Gk/gk-2000-questions.html', 'r', encoding='utf-8') as f:
    content = f.read()

new_css = """
@import url('https://fonts.googleapis.com/css2?family=Tiro+Bangla:ital@0;1&display=swap');
* { margin:0; padding:0; box-sizing:border-box; }
html { scroll-behavior: smooth; }

body {
  font-family: 'Tiro Bangla', serif;
  background: #f0f4f8;
  color: #2d3436;
  line-height: 1.9;
  padding: 15px;
  font-size: 17px;
}

.container {
  max-width: 1100px;
  margin: 0 auto;
  background: #ffffff;
  box-shadow: 0 10px 40px rgba(0,0,0,0.08);
  border-radius: 16px;
  overflow: hidden;
}

header {
  background: linear-gradient(135deg, #4a90d9 0%, #667eea 100%);
  color: #fff;
  text-align: center;
  padding: 40px 20px;
  border-bottom: 4px solid #ffd700;
}
header h1 { font-size: 2.3em; font-weight: 900; text-shadow: 2px 2px 4px rgba(0,0,0,0.3); margin-bottom: 8px; }
header h2 { font-size: 1.15em; font-weight: 500; color: #fff8dc; }
header p { font-size: 1em; margin-top: 10px; opacity: 0.9; }

section { padding: 25px 20px; border-bottom: 1px solid #eee; }
section h2.section-title {
  background: linear-gradient(90deg, #4a90d9, #667eea);
  color: #fff;
  padding: 14px 20px;
  border-radius: 10px;
  margin-bottom: 20px;
  font-size: 1.5em;
  text-align: center;
  box-shadow: 0 4px 12px rgba(74,144,217,0.25);
}

/* Question Blocks - LIGHT pastel backgrounds */
.qblock {
  background: #fafbfc;
  border-left: 5px solid #4a90d9;
  margin-bottom: 16px;
  padding: 14px 18px;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
  transition: box-shadow 0.2s;
}
.qblock:hover {
  box-shadow: 0 4px 16px rgba(0,0,0,0.08);
}
.qblock:nth-child(4n+1) { background: #f8fffe; border-left-color: #27ae60; }
.qblock:nth-child(4n+2) { background: #fffcf5; border-left-color: #e67e22; }
.qblock:nth-child(4n+3) { background: #f5f8ff; border-left-color: #3498db; }
.qblock:nth-child(4n+4) { background: #fdf5ff; border-left-color: #8e44ad; }

.qblock .q { color: #1a1a2e; font-weight: 700; font-size: 1em; margin-bottom: 6px; }
.qblock .q .qnum {
  background: #4a90d9;
  color: #fff;
  padding: 2px 10px;
  border-radius: 50px;
  font-size: 0.85em;
  margin-right: 8px;
  display: inline-block;
}

.qblock .a { color: #c0392b; font-weight: 700; margin: 6px 0; font-size: 1em; }
.qblock .a .lbl {
  background: #fef9e7;
  color: #c0392b;
  padding: 2px 10px;
  border-radius: 4px;
  font-weight: 800;
  margin-right: 6px;
  border: 1px solid #f0e68c;
}
.qblock .a .ans { color: #c0392b; font-weight: 800; }

.qblock .ex {
  color: #34495e;
  font-size: 1em;
  background: #f8f9fa;
  padding: 10px 14px;
  border-radius: 8px;
  border-left: 3px solid #3498db;
  margin-top: 8px;
}
.qblock .ex .lbl { color: #2980b9; font-weight: 800; }

/* Side Navigation */
.hamburger-btn {
  position: fixed;
  top: 12px;
  left: 12px;
  z-index: 10001;
  background: #4a90d9;
  color: #fff;
  border: none;
  font-size: 24px;
  width: 44px;
  height: 44px;
  border-radius: 10px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 3px 10px rgba(74,144,217,0.3);
}
.side-nav-overlay { position:fixed; top:0; left:0; width:100%; height:100%; background:rgba(0,0,0,0.4); z-index:10002; display:none; }
.side-nav-overlay.active { display:block; }
.side-nav {
  position: fixed;
  top: 0;
  left: -300px;
  width: 280px;
  height: 100%;
  background: #2c3e50;
  z-index: 10003;
  transition: left 0.3s ease;
  overflow-y: auto;
  box-shadow: 3px 0 15px rgba(0,0,0,0.2);
}
.side-nav.active { left: 0; }
.side-nav-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 18px;
  background: #34495e;
  border-bottom: 2px solid #4a90d9;
}
.side-nav-header h3 { color: #ffd700; font-size: 1.1em; }
.side-nav-close { background:none; border:none; color:#ecf0f1; font-size:26px; cursor:pointer; }
.side-nav ul { list-style:none; padding:8px 0; }
.side-nav ul li { border-bottom: 1px solid #34495e; }
.side-nav ul li a {
  display: block;
  padding: 13px 18px;
  color: #ecf0f1;
  text-decoration: none;
  font-size: 0.95em;
  transition: all 0.2s;
}
.side-nav ul li a:hover { background: #34495e; color: #ffd700; }

.back-to-top {
  position: fixed;
  bottom: 18px;
  right: 18px;
  background: #4a90d9;
  color: #fff;
  border: none;
  width: 42px;
  height: 42px;
  border-radius: 50%;
  font-size: 20px;
  cursor: pointer;
  box-shadow: 0 3px 10px rgba(74,144,217,0.3);
  z-index: 9999;
}

.badge { display:inline-block; background:#e74c3c; color:#fff; padding:2px 8px; border-radius:50px; font-size:.82em; margin-left:6px; }

footer {
  background: #2c3e50;
  color: #ecf0f1;
  text-align: center;
  padding: 25px 20px;
  font-size: 0.95em;
}

@media print { body{background:#fff;padding:0} .container{box-shadow:none} .qblock{page-break-inside:avoid} }
"""

# Replace <style>...</style> content using regex
content = re.sub(r'<style[^>]*>.*?</style>', '<style>' + new_css + '</style>', content, flags=re.DOTALL)

# Write modified file back
with open('/projects/sandbox/Gk/gk-2000-questions.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("CSS replaced successfully!")
