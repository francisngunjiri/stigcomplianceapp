import xml.etree.ElementTree as ET

class STIGParser:
    def __init__(self, xml_file):
        self.xml_file = xml_file
        self.namespaces = {
            'xccdf': 'http://checklists.nist.gov/xccdf/1.2',
            'dc': 'http://purl.org/dc/elements/1.1/'
        }

    def parse(self):
        tree = ET.parse(self.xml_file)
        root = tree.getroot()
        rules = []

        # Parse Group/Rule elements from STIG XCCDF
        for group in root.findall('.//xccdf:Group', self.namespaces):
            vuln_id = group.attrib.get('id', 'N/A')
            title_elem = group.find('xccdf:title', self.namespaces)
            title = title_elem.text if title_elem is not None else 'No Title'
            
            rule = group.find('xccdf:Rule', self.namespaces)
            severity = rule.attrib.get('severity', 'medium') if rule is not None else 'medium'
            
            rules.append({
                'vuln_id': vuln_id,
                'title': title,
                'severity': severity,
                'status': 'Open'  # Simulated baseline check status
            })
            
        return rules