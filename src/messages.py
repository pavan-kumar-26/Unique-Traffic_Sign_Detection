# Maps exact class names to friendly spoken messages
NAME_TO_MESSAGE = {
    "Stop": "Stop sign ahead. Please stop safely.",
    "No Entry": "No Entry ahead. Do not proceed.",
    "No Parking": "No Parking zone.",
    "SpeedLimit20": "Speed limit twenty kilometers per hour.",
    "SpeedLimit30": "Speed limit thirty kilometers per hour.",
    "SpeedLimit40": "Speed limit forty kilometers per hour.",
    "SpeedLimit50": "Speed limit fifty kilometers per hour.",
    "SpeedLimit60": "Speed limit sixty kilometers per hour.",
    "SpeedLimit80": "Speed limit eighty kilometers per hour.",
    "Sharp Turn Left": "Sharp left turn ahead. Slow down.",
    "Sharp Turn Right": "Sharp right turn ahead. Slow down.",
    "Pedestrian Crossing": "Pedestrian crossing ahead. Please slow down.",
    "Give Way": "Give way ahead. Yield to other traffic.",
    "School Ahead": "School ahead. Drive carefully."
}

def message_for(name: str) -> str:
    return NAME_TO_MESSAGE.get(name, name.replace('_', ' '))
