from ClaudeReason import claude_reasoning
from ToolExecutor import execute_tool
from ClaudeSynthesize import synthesize_chat

from Chat import Chat

current_chat = Chat(turn_count=10)

current_executed_function = ""

user_directory = ""
image_embeds = None
image_metadata = None
image_indexes = None
user_query_embed = None


while True:
   
    user_input = input(
        "\nImage Caption Search\n"
        "--------------------\n"
        "Describe what you're looking for and I'll find the most semantically similar images in your collection.\n"
        "Example: \"a dog playing in the snow\" or \"sunset over the ocean\"\n"
        "(type 'exit' to quit)\n\n"
        "Search: "
    )
    
    if user_input.lower() == "exit":
        
        break
    
    while current_executed_function != "end_tool_selection" and current_chat.get_turn_count() > 0:
        
        result = claude_reasoning(user_input=user_input, chat_history=current_chat.get_chat_history())
        current_chat.add_to_chat_history(result)
        
        tool_result = execute_tool(
            result.selected_function,
            user_directory=user_directory,
            image_embeds=image_embeds,
            image_metadata=image_metadata,
            image_indexes=image_indexes,
            user_query_embed=user_query_embed,
            summary=user_input,
        )
        
        current_executed_function = result.selected_function
        
        if result.selected_function == "user_select_directory" and isinstance(tool_result, str):
            user_directory = tool_result
        
        elif result.selected_function == "embed_directory" and isinstance(tool_result, tuple):
            image_metadata, image_embeds = tool_result
        
        elif result.selected_function == "locate_image_indexes":
            image_indexes = tool_result
        
        elif result.selected_function == "embed_text":
            user_query_embed = tool_result
        
        current_chat.add_to_chat_history(tool_result)
        
        current_chat.decrement_turn_count()
        
    break


summary = synthesize_chat(current_chat.get_chat_history())

print(summary.summary)