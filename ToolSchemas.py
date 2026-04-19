tool_schema = [
    {
        "name": "user_select_directory",
        "description": "Opens up a separate window for the user so they can choose a directory that the program will then use to scan for images.",
        "input_schema": {
            "type": "object",
            "properties": {}
        },
        "required": []
    },
    {
        "name": "embed_directory",
        "description": """Takes user provided directory path and filters it for files that are image adjacent. The images are then converted to bytes and converted 
        to base64. These bytes are then sent to an LLM to be summarized. The image summarization is then embedded and added to a list of other images that went through the same 
        process and ultimatley returned as a numpy array.""",
        "input_schema": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Contains the direct file path to the directory a user selects"
                } 
            }
        },
        "required": ["directory"]
    },
    {
        "name": "locate_image_indexes",
        "description": """Takes embedded arrays for multiple images and an embedded response from a user and uses a cosine similarity that checks 
        the vectors of both to check for their similarities that are that are returned in the form of a flattened array. The array is then passed 
        through a numpy argsort that checks for the top 3 similar image results compared against the user query. The function then returns out an 
        array of indexes of the images in order from most-similar to less-similar.""",
        "input_schema": {
            "type": "object",
            "properties": {
                "image_embeds": {
                    "type": "numpy.ndarray",
                    "description": "Array of arrays that each contain the embedded values of individual images."
                },
                "user_query_embed": {
                    "type": "numpy.ndarray",
                    "description": "Array of array that containst the embedded text of the user query"
                }
            }
        },
        "required": ["image_embeds", "user_query_embed"]
    },
    {
        "name": "embed_text",
        "description": "Takes an input of any string of text and embeds it with Voyage. The function returns out a numpy array of the embedded text.",
        "input_schema": {
            "type": "object",
            "properties": {
                "summary": {
                    "type": "string",
                    "description": "The inputted text that's embedded by the function."
                }
            }
        },
        "required": ["summary"]
    },
    {
      "name": "open_image",
      "description": "makes use of the 'PIL' library to open an image of a specified path in an external window."  ,
      "input_schema": {
          "type": "object",
          "properties": {
              "path": {
                  "type": "string",
                  "description": "The direct path to an image to be opened"
              }
          }
      }
    },
    {
        "name": "end_tool_selection",
        "description": "Function used to signal the end of the tool calling process and ReAct loop",
        "input_schema": {
            "type": "object",
            "properties": {}
        },
        "required": []
    }
]