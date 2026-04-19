from ToolSchemas import tool_schema

_xml_template = "<tool name='{tool_name}'>\n\t<description>\n\t\t{description}\n\t</description>\n</tool>\n"

TOOLS_XML = "".join(
    _xml_template.format(tool_name=t["name"], description=t["description"])
    for t in tool_schema
)

def convert_tools_to_xml() -> str:
    return TOOLS_XML