import xml.etree.ElementTree as ET
import re
import math

tree = ET.parse('d:/GitHub/Study/S8/PowerBI/file.svg')
root = tree.getroot()
ns = {'svg': 'http://www.w3.org/2000/svg'}
ET.register_namespace('', ns['svg'])

def get_centroid(path_str):
    # simple heuristic: find all numbers, average x and y
    nums = re.findall(r'-?\d+\.?\d*', path_str)
    if len(nums) < 2: return 0, 0
    xs = [float(nums[i]) for i in range(0, len(nums)-1, 2)]
    ys = [float(nums[i]) for i in range(1, len(nums), 2)]
    return sum(xs)/len(xs), sum(ys)/len(ys)

paths = root.findall('.//svg:path', ns)
# Let's see the bounds
centroids = []
for p in paths:
    d = p.get('d', '')
    x, y = get_centroid(d)
    area = len(re.findall(r'-?\d+\.?\d*', d)) # rough proxy for complexity/area
    centroids.append((x, y, area, p))

# Find center of the stadium
cx = sum(x for x, y, a, p in centroids) / len(centroids)
cy = sum(y for x, y, a, p in centroids) / len(centroids)

# We can categorize paths by quadrant
# north: y < cy
# south: y > cy
# east: x > cx
# west: x < cx
print("Center:", cx, cy)
print("Total paths:", len(paths))

dot_paths = [c for c in centroids if c[2] <= 20] # simple paths
bg_paths = [c for c in centroids if c[2] > 20]

print("Dots count:", len(dot_paths))
print("BG count:", len(bg_paths))
