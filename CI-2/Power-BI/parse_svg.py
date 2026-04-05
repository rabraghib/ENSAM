import xml.etree.ElementTree as ET

tree = ET.parse('d:/GitHub/Study/S8/PowerBI/file.svg')
root = tree.getroot()
ns = {'svg': 'http://www.w3.org/2000/svg'}

tags_count = {}
for elem in root.iter():
    tag = elem.tag.split('}')[-1]
    tags_count[tag] = tags_count.get(tag, 0) + 1

print('Tags count:', tags_count)

groups = root.findall('.//svg:g', ns)
print('Number of groups (g):', len(groups))
for idx, g in enumerate(groups[:30]):
    print(f"Group {idx} id: {g.get('id')}, class: {g.get('class')}, num_children: {len(g)}")
