

tools = [
            {
                "type": "function",
                "function":{
                            "name":"check_calender",
                            "description": "check calender event",
                            "parameters": {
                                            "type": "object",
                                            "properties": {
                                                "data": {"type":"string"}
                                    },
                                            "required":["date"]
                                }
                            },
            }
        ]

def check_calender(date):
    return "10 am:Breakfast with daughter, 2 pm: trip to the grocery store"

def execute_tool(name, args):
    if(name == "check_calender"):
        return check_calender(**args)
    return f"Unknown function {name}"