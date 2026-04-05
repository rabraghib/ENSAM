import xml.etree.ElementTree as ET
import re
import math

# Parse the original SVG
tree = ET.parse('d:/GitHub/Study/S8/PowerBI/file.svg')
root = tree.getroot()
ns = {'svg': 'http://www.w3.org/2000/svg'}
ET.register_namespace('', ns['svg'])

def get_centroid(path_str):
    nums = re.findall(r'-?\d+\.?\d*', path_str)
    if len(nums) < 2: return 0, 0
    xs = [float(nums[i]) for i in range(0, len(nums)-1, 2)]
    ys = [float(nums[i]) for i in range(1, len(nums), 2)]
    return sum(xs)/len(xs), sum(ys)/len(ys)

paths = root.findall('.//svg:path', ns)
# Collect paths and remove them from their original parent (by clearing the root or finding their parents)
# It's an exported SVG, so likely all paths are under the root or under a single Layer_1 group.
# Let's cleanly rebuild the SVG tree.

# Get viewBox and other root attributes
new_root = ET.Element('svg', root.attrib)

# Add a style definition for active/muted dots and backgrounds
style = ET.SubElement(new_root, 'style')
style.text = '''
    .dot { transition: fill 0.5s ease, opacity 0.5s ease; opacity: 0.2; }
    .dot.active { opacity: 1.0; }
    .zone-bg { transition: fill 0.5s ease, opacity 0.5s ease; }
'''

centroids = []
for p in paths:
    d = p.get('d', '')
    x, y = get_centroid(d)
    area = len(re.findall(r'-?\d+\.?\d*', d))
    is_dot = area <= 20
    centroids.append({'x': x, 'y': y, 'is_dot': is_dot, 'elem': p})

# calculate overall centroid
cx = sum(c['x'] for c in centroids) / len(centroids)
cy = sum(c['y'] for c in centroids) / len(centroids)

zones = {
    'zone1': {'bg': [], 'dots': []}, # North
    'zone2': {'bg': [], 'dots': []}, # East
    'zone3': {'bg': [], 'dots': []}, # South
    'zone4': {'bg': [], 'dots': []}  # West
}

for c in centroids:
    angle = math.degrees(math.atan2(c['y'] - cy, c['x'] - cx))
    
    if -135 <= angle < -45:
        zone = 'zone1' # North
    elif -45 <= angle < 45:
        zone = 'zone2' # East
    elif 45 <= angle < 135:
        zone = 'zone3' # South
    else:
        zone = 'zone4' # West
        
    if c['is_dot']:
        zones[zone]['dots'].append(c)
    else:
        zones[zone]['bg'].append(c)

# We also want a global text element
global_text = ET.SubElement(new_root, 'text', {
    'id': 'global_attendance',
    'x': str(cx),
    'y': str(cy),
    'font-size': '64px',
    'font-family': 'Montserrat, sans-serif',
    'font-weight': 'bold',
    'fill': 'white',
    'text-anchor': 'middle',
    'dominant-baseline': 'middle'
})
global_text.text = '0 / 20000'

# Create groups for each zone
for zone_idx in range(1, 5):
    zone_name = f'zone{zone_idx}'
    
    zone_group = ET.SubElement(new_root, 'g', {'id': zone_name})
    
    # Backgrounds
    bg_group = ET.SubElement(zone_group, 'g', {'id': f'{zone_name}_bg', 'class': 'zone-bg'})
    for c in zones[zone_name]['bg']:
        old_elem = c['elem']
        new_elem = ET.SubElement(bg_group, 'path', old_elem.attrib)
        # We might remove the fixed fill to allow CSS control, but let's keep it and change via node-red
        
    # Dots
    dots_group = ET.SubElement(zone_group, 'g', {'id': f'{zone_name}_dots'})
    # Sort dots by distance from center maybe, or randomly, or by y to fill bottom to top?
    # Sorting by y is a common way to fill from bottom up, or by distance from center
    # Let's sort dots by distance so they fill from inside out
    def dist_from_center(dot):
        return math.hypot(dot['x'] - cx, dot['y'] - cy)
    sorted_dots = sorted(zones[zone_name]['dots'], key=dist_from_center)
    
    for i, c in enumerate(sorted_dots):
        attribs = c['elem'].attrib.copy()
        # Add classes
        current_class = attribs.get('class', '')
        attribs['class'] = f"dot {zone_name}_dot {current_class}".strip()
        ET.SubElement(dots_group, 'path', attribs)

# Save the template
tree_out = ET.ElementTree(new_root)
tree_out.write('d:/GitHub/Study/S8/PowerBI/ui_svg_template.svg', encoding='utf-8', xml_declaration=True)
print("Template saved to ui_svg_template.svg")

# Print some stats for the formatting function
for zone_idx in range(1, 5):
    zone_name = f'zone{zone_idx}'
    print(f"{zone_name} has {len(zones[zone_name]['dots'])} dots")
