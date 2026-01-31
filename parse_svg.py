import xml.etree.ElementTree as ET

def create_simplified_svg(input_file, output_file):
    tree = ET.parse(input_file)
    root = tree.getroot()
    namespace = '{http://www.w3.org/2000/svg}'
    path_element = root.find(f'.//{namespace}path')

    if path_element is not None:
        new_root = ET.Element('svg', {
            'width': root.get('width') or "800",
            'height': root.get('height') or "600",
            'viewBox': root.get('viewBox') or "0 0 800 600",
            'xmlns': 'http://www.w3.org/2000/svg'
        })
        new_path = ET.Element('path', {'d': path_element.get('d')})
        new_root.append(new_path)
        new_tree = ET.ElementTree(new_root)
        new_tree.write(output_file)

if __name__ == '__main__':
    create_simplified_svg('gb-01.svg', 'simplified.svg')