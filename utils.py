def agent_output_to_str(block):
    if isinstance(block, str):
        return block
    
    if isinstance(block, dict):
        return block.get('text', '')
    
    if isinstance(block, list):
        return "".join([agent_output_to_str(b) for b in block])
    
    return ""
