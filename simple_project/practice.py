# # # # # # # emp = {
# # # # # # #     "id": 123,
# # # # # # #     "name": "amar",
# # # # # # #     "role": "devoloper"
# # # # # # # }


# # # # # # # emp["salary"] = 50000


# # # # # # # for k, v in emp.items():
# # # # # # #     print(k,v)

# # # # # # # nums = [1,1,2,3,3,4]
# # # # # # # print(set(nums))

# # # # # # def greet():
# # # # # #     print("hello")

# # # # # # greet()

# # # # # def add(a, b):
# # # # #     return a+b

# # # # # result = add(10, 4)
# # # # # print(result)


# # # # def add(*args):
# # # #     total = 0
# # # #     for num in args:
# # # #         total += num
# # # #     return total

# # # # print(add(1,2,3,4,5))

# # # def display(**kwargs):
# # #     for key, value in kwargs.items():
# # #         print(key, value)

# # # display(name="amar", age=23, class_ = 6)


# # x = 10

# # def test():
# #     x = 4
# #     print(x)

# # test()
# # print(x)


# # square =  lambda x : x * x

# # print(square(5))

# rows = 6

# # for i in range(rows):
# #     for j in range(rows - i - 1):
# #         print(" ", end="")

# #     for j in range(2 * i + 1):
# #         print("*", end="")

# #     print()


# # for i in range(5):
# #     x = "*"
# #     x = x*i
# #     print(f'{x: ^10}')

# # for i in range(5):
# #     x = '*'
# #     x = x*(5-i)
# #     print(f"{x: ^10}")

# # user = int(input("Enter your age: "))

# # if user >= 18:
# #     print("eligible to vote")
    
# # else:
# #     print("not eligible")


# # a = int(input("enter first number: "))
# # b  = int(input("Enter seccond number: "))

# # largest = max(a,b)


# # if a == b:
# #     print("both number are equal")

# # else:
# #     print(f"the largest number is: {largest}")

# # import tkinter as tk
# # from time import strftime


# # root = tk.Tk()

# # root.title("Floating clock")

# # root.attributes("-topmost", True)

# # root.configure(bg="black")

# # root.geometry("250x80")

# # root.overrideredirect(True)

# # clock_label = tk.Label(
# #     root,
# #     font = ("Segoe UI", 28, 'bold'),
# #     bg = "black",
# #     fg = "cyan"

# # )

# # clock_label.pack(expand=True)

# # def update_time():
# #     current_time = strftime("%H:%M:%S")
# #     clock_label.config(text = current_time)
# #     clock_label.after(1000, update_time)


# # def start_move(event):
# #     root.x = event.x
# #     root.y = event.y

# # def move_window(event):

# #     deltax = event.x - root.x
# #     deltay = event.y - root.y
# #     x = root.winfo_x() + deltax
# #     y = root.winfo_y()  + deltay
# #     root.geometry(f"+{x}+{y}")


# # root.bind("<Button-1>", start_move)
# # root.bind("<B1-Motion>", move_window)


# # update_time()

# # root.mainloop()

# import folium
# from folium.plugins import MiniMap, Fullscreen

# # -----------------------------
# # TRIP DATA
# # -----------------------------

# trip_stops = [
#     {
#         "day": 1,
#         "name": "India Gate",
#         "coords": [28.6129, 77.2295],
#         "description": "Famous war memorial in Delhi",
#         "category": "sightseeing"
#     },

#     {
#         "day": 1,
#         "name": "Connaught Place Restaurant",
#         "coords": [28.6315, 77.2167],
#         "description": "Lunch stop",
#         "category": "food"
#     },

#     {
#         "day": 2,
#         "name": "Red Fort",
#         "coords": [28.6562, 77.2410],
#         "description": "Historic fort in Delhi",
#         "category": "sightseeing"
#     },

#     {
#         "day": 2,
#         "name": "Hotel Taj",
#         "coords": [28.6139, 77.2090],
#         "description": "Night stay hotel",
#         "category": "hotel"
#     }
# ]

# # -----------------------------
# # COLOR FOR EACH DAY
# # -----------------------------

# day_colors = {
#     1: "blue",
#     2: "green",
#     3: "red",
#     4: "purple"
# }

# # -----------------------------
# # ICONS FOR CATEGORY
# # -----------------------------

# category_icons = {
#     "food": "cutlery",
#     "hotel": "home",
#     "sightseeing": "camera",
#     "activity": "star"
# }

# # -----------------------------
# # CREATE MAP
# # -----------------------------

# trip_map = folium.Map(
#     location=[28.6139, 77.2090],
#     zoom_start=12
# )

# # -----------------------------
# # STORE COORDINATES DAY-WISE
# # -----------------------------

# day_routes = {}

# # -----------------------------
# # ADD MARKERS
# # -----------------------------

# for stop in trip_stops:

#     day = stop["day"]

#     # Create popup HTML
#     popup_html = f"""
#     <h3>{stop['name']}</h3>
#     <b>Category:</b> {stop['category']} <br>
#     <b>Description:</b> {stop['description']}
#     """

#     # Create marker
#     folium.Marker(
#         location=stop["coords"],

#         popup=folium.Popup(
#             popup_html,
#             max_width=300
#         ),

#         tooltip=stop["name"],

#         icon=folium.Icon(
#             color=day_colors[day],
#             icon=category_icons[stop["category"]],
#             prefix='fa'
#         )

#     ).add_to(trip_map)

#     # Store coordinates for route drawing
#     if day not in day_routes:
#         day_routes[day] = []

#     day_routes[day].append(stop["coords"])

# # -----------------------------
# # DRAW ROUTES
# # -----------------------------

# for day, coords in day_routes.items():

#     folium.PolyLine(
#         locations=coords,
#         color=day_colors[day],
#         weight=5,
#         opacity=0.8,
#         tooltip=f"Day {day} Route"
#     ).add_to(trip_map)

# # -----------------------------
# # ADD MINIMAP
# # -----------------------------

# MiniMap().add_to(trip_map)

# # -----------------------------
# # ADD FULLSCREEN BUTTON
# # -----------------------------

# Fullscreen().add_to(trip_map)

# # -----------------------------
# # ADD LAYER CONTROL
# # -----------------------------

# folium.LayerControl().add_to(trip_map)

# # -----------------------------
# # AUTO FIT MAP
# # -----------------------------

# all_coords = [stop["coords"] for stop in trip_stops]

# trip_map.fit_bounds(all_coords)

# # -----------------------------
# # SAVE MAP
# # -----------------------------

# trip_map.save("trip_map.html")

# print("Map generated successfully!")



# number  = []


# for i in range(1,6):

#     number.append(i)

# print(number)


#using list comprehension

# numbers = [i for i in range(1,6)]

# print(numbers)

# number = [i for i in range(1, 11) if i % 2 ==0]

# print(number)


def calculator():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    operation = input("enter oprator..+,-,*, /: ")
    if operation == "+":
        return num1 + num2
    
    elif operation == '-':
        return  num1- num2
    
    elif operation == '*':
        return num1 * num2
    
    elif operation == '/':
        return num1/num2
    elif operation == "//":
        return num1//num2
    
    else:
        print("invailed number")



result = calculator()

print(result)