import pprint

heigth = 1080
width = 1920

template = {"x-value": 1.0,
        "y-value": 1.0,
        "zoom_factor": 1.0}

positions = []

rows = 0
# columns = 0

def get_values():
    global rows
    while True:
        try:
            rows = int(input("Type in your number of rows. Number of columns automatically is the same number: "))
        except Exception as e:
            print(f"Invalid input: {e}")
            continue
        
        if rows < 2:
            print("Number must be larger than 1.")
            continue
        
        """
        try:
            columns = int(input("Type in your number of columns."))
        except Exception as e:
            print("Invalid input: {e}")
            continue
        
        if columns < 2:
            print("Number must be larger than 1.")
            continue
        """
        break

get_values()


box_heigth = heigth / rows
box_width = width / rows

print(f"box_height: {box_heigth}, box_width: {box_width}")

def print_result():
    for x, entry in enumerate(positions):
        pprint.pprint(f"[{x+1}]  [zoom factor: {entry['zoom_factor']}]; [x-value: {entry['x-value']}]; [y-value: {entry['y-value']}]")

def calculate_coordinates():
    global rows
    for x in range(0, rows):
        row_width = box_width * (x+1)
        for y in range(0, rows):
            box_coordinates = {"x_1": row_width - box_width,
                        "x_2": row_width,
                        "y_1": 1.0,
                        "y_2": 1.0}

            entry = template.copy()
            column_heigth = box_heigth * (y+1)
            box_coordinates["y_1"] = column_heigth - box_heigth
            box_coordinates["y_2"] = column_heigth
            
            middle_x = (box_coordinates["x_2"] - box_coordinates["x_1"]) / 2 
            middle_y = (box_coordinates["y_2"] - box_coordinates["y_1"]) / 2 

            x_coordinate = ((width / 2) - (box_coordinates["x_1"] + middle_x)) * (-1)
            y_coordinate = (heigth / 2) - (box_coordinates["y_1"] + middle_y)

            entry["x-value"] = x_coordinate
            entry["y-value"] = y_coordinate
            zoom_factor = float(1 / rows)
            entry["zoom_factor"] = round(zoom_factor, 3)

            positions.append(entry)
            

calculate_coordinates()
print_result()