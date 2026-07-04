

def classify_pixel(red: int, green: int, blue: int) -> str:
    """Classify one RGB pixel as soil, bedrock, sand, or rock."""
    brightness = (red + green + blue) / 3
    warmth = red - blue

    if brightness < 75:
        return "rock"
    if brightness > 145 and warmth > 45:
        return "sand"
    if abs(red - green) < 28 and abs(green - blue) < 28:
        return "bedrock"
    return "soil"
