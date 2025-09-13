from langchain_community.agent_toolkits import FileManagementToolkit

# file management tool
file_tools = FileManagementToolkit(
    root_dir=".data",
    selected_tools=["read_file", "write_file", "list_directory"],
).get_tools()

read_tool,write_tool,list_tool = file_tools
