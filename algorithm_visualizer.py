import sqlite3
import pandas as pd
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import random

DB_NAME = 'data.db'

def load_data():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql('SELECT value FROM numbers ORDER BY id;', conn)
    conn.close()
    return df['value'].tolist()

def save_data(data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM numbers')
    cursor.executemany('INSERT INTO numbers (value) VALUES (?)', [(v,) for v in data])
    conn.commit()
    conn.close()

def visualize_matplotlib(data):
    plt.bar(range(len(data)), data, color='skyblue')
    plt.xlabel('Index')
    plt.ylabel('Value')
    plt.title('Current Numbers from SQL')
    plt.show()

def generate_new_data(canvas):
    new_data = [random.randint(1, 50) for _ in range(15)]
    save_data(new_data)
    draw_bars(canvas, new_data)
    return new_data

def draw_bars(canvas, data, color_array=None):
    canvas.delete("all")
    if not data:
        return
    canvas_width = int(canvas['width'])
    canvas_height = int(canvas['height'])
    bar_width = canvas_width / len(data)
    max_val = max(data)
    if not color_array:
        color_array = ['blue'] * len(data)
    for i, val in enumerate(data):
        x0 = i * bar_width
        y0 = canvas_height - (val / max_val * (canvas_height - 20))
        x1 = (i + 1) * bar_width
        y1 = canvas_height
        canvas.create_rectangle(x0, y0, x1, y1, fill=color_array[i])
        canvas.create_text(x0 + bar_width / 2, y0 - 10, text=str(val), font=("Arial", 10), fill="black")

def bubble_sort(data, canvas, speed, callback):
    n = len(data)
    def sort_step(i, j):
        if i < n:
            if j < n - i - 1:
                color_array = ['blue'] * n
                color_array[j] = color_array[j + 1] = 'red'
                if data[j] > data[j + 1]:
                    data[j], data[j + 1] = data[j + 1], data[j]
                draw_bars(canvas, data, color_array)
                canvas.after(speed, sort_step, i, j + 1)
            else:
                sort_step(i + 1, 0)
        else:
            callback(data)
    sort_step(0,0)

def selection_sort(data, canvas, speed, callback):
    n = len(data)
    def sort_step(i, j, min_idx):
        if i < n - 1:
            if j < n:
                color_array = ['blue'] * n
                color_array[min_idx] = 'green'
                color_array[j] = 'red'
                if data[j] < data[min_idx]:
                    min_idx = j
                draw_bars(canvas, data, color_array)
                canvas.after(speed, sort_step, i, j + 1, min_idx)
            else:
                data[i], data[min_idx] = data[min_idx], data[i]
                sort_step(i + 1, i + 2, i + 1)
        else:
            callback(data)
    sort_step(0,1,0)

def insertion_sort(data, canvas, speed, callback):
    n = len(data)
    def sort_step(i, j):
        if i < n:
            if j > 0 and data[j] < data[j - 1]:
                data[j], data[j -1] = data[j -1], data[j]
                color_array = ['blue'] * n
                color_array[j] = color_array[j - 1] = 'red'
                draw_bars(canvas, data, color_array)
                canvas.after(speed, sort_step, i, j - 1)
            else:
                sort_step(i + 1, i + 1)
        else:
            callback(data)
    sort_step(1,1)

def merge_sort(data, canvas, speed, callback):
    # Wrapper for recursive merge sort with animation
    n = len(data)
    steps = []

    def merge(left, right):
        result = []
        while left and right:
            if left[0] <= right[0]:
                result.append(left.pop(0))
            else:
                result.append(right.pop(0))
        result.extend(left)
        result.extend(right)
        return result

    def merge_sort_recursive(arr):
        if len(arr) <=1:
            return arr
        mid = len(arr)//2
        left = merge_sort_recursive(arr[:mid])
        right = merge_sort_recursive(arr[mid:])
        merged = merge(left,right)
        steps.append(list(merged))
        return merged

    merge_sort_recursive(list(data)) # record steps only, not sort original

    def animate(idx=0):
        if idx < len(steps):
            draw_bars(canvas, steps[idx])
            canvas.after(speed, animate, idx+1)
        else:
            callback(steps[-1] if steps else data)
    animate()

def quick_sort(data, canvas, speed, callback):
    n = len(data)
    steps = []

    def quick_sort_recursive(arr):
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr)//2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        sorted_left = quick_sort_recursive(left)
        sorted_right = quick_sort_recursive(right)
        result = sorted_left + middle + sorted_right
        steps.append(result)
        return result

    quick_sort_recursive(list(data))

    def animate(idx=0):
        if idx < len(steps):
            draw_bars(canvas, steps[idx])
            canvas.after(speed, animate, idx + 1)
        else:
            callback(steps[-1] if steps else data)
    animate()

def heap_sort(data, canvas, speed, callback):
    n = len(data)
    arr = list(data)
    steps = []

    def heapify(arr, n, i):
        largest = i
        l = 2 * i +1
        r = 2 * i +2

        if l < n and arr[l] > arr[largest]:
            largest = l
        if r < n and arr[r] > arr[largest]:
            largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            steps.append(list(arr))
            heapify(arr, n, largest)

    for i in range(n//2 -1, -1,-1):
        heapify(arr, n, i)
    for i in range(n-1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        steps.append(list(arr))
        heapify(arr, i, 0)

    def animate(idx=0):
        if idx < len(steps):
            draw_bars(canvas, steps[idx])
            canvas.after(speed, animate, idx + 1)
        else:
            callback(steps[-1] if steps else data)
    animate()

def shell_sort(data, canvas, speed, callback):
    n = len(data)
    arr = list(data)
    steps = []
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j-gap]
                j -= gap
                steps.append(list(arr))
            arr[j] = temp
        gap //= 2

    def animate(idx=0):
        if idx < len(steps):
            draw_bars(canvas, steps[idx])
            canvas.after(speed, animate, idx+1)
        else:
            callback(steps[-1] if steps else data)
    animate()

def counting_sort(data, canvas, speed, callback):
    max_val = max(data) if data else 0
    count = [0] * (max_val + 1)
    for num in data:
        count[num] += 1
    sorted_arr = []
    steps = []
    for i, c in enumerate(count):
        sorted_arr.extend([i]*c)
        steps.append(sorted_arr[:])
    def animate(idx=0):
        if idx < len(steps):
            draw_bars(canvas, steps[idx] + [0]*(len(data) - len(steps[idx])))
            canvas.after(speed, animate, idx+1)
        else:
            callback(sorted_arr)
    animate()

def bucket_sort(data, canvas, speed, callback):
    bucket_count = 5
    buckets = [[] for _ in range(bucket_count)]
    max_val = max(data) if data else 0
    for num in data:
        idx = bucket_count * num // (max_val + 1)
        buckets[idx].append(num)

    for i in range(bucket_count):
        buckets[i].sort()
    sorted_arr = []
    steps = []
    for b in buckets:
        sorted_arr.extend(b)
        steps.append(sorted_arr[:])
    def animate(idx=0):
        if idx < len(steps):
            draw_bars(canvas, steps[idx] + [0]*(len(data)-len(steps[idx])))
            canvas.after(speed, animate, idx+1)
        else:
            callback(sorted_arr)
    animate()

ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort,
    "Shell Sort": shell_sort,
    "Counting Sort": counting_sort,
    "Radix Sort": counting_sort,  # Radix uses counting sort as part, simplified here
    "Bucket Sort": bucket_sort,
}

def run_algorithm(name, data, canvas, speed, on_complete):
    if name not in ALGORITHMS:
        messagebox.showerror("Algorithm Error", f"Algorithm '{name}' is not implemented.")
        return
    ALGORITHMS[name](list(data), canvas, speed, on_complete)

def main():
    root = tk.Tk()
    root.title("Algorithm Visualizer")

    canvas = tk.Canvas(root, width=700, height=300, bg='white')
    canvas.pack(pady=20)

    data = load_data()

    speed_scale = tk.Scale(root, from_=50, to=2000, length=300, label="Animation Speed (ms)", orient=tk.HORIZONTAL)
    speed_scale.set(500)
    speed_scale.pack()

    def on_sort_complete(sorted_arr):
        save_data(sorted_arr)
        draw_bars(canvas, sorted_arr)
        messagebox.showinfo("Sorting Complete", "Array sorted and saved to database!")

    draw_bars(canvas, data)

    controls_frame = tk.Frame(root)
    controls_frame.pack(pady=10)

    algo_var = tk.StringVar(value="Bubble Sort")
    algo_menu = tk.OptionMenu(controls_frame, algo_var, *ALGORITHMS.keys())
    algo_menu.grid(row=0, column=0, padx=5)

    btn_start = tk.Button(controls_frame, text="Start Sorting",
                          command=lambda: run_algorithm(algo_var.get(), data, canvas, speed_scale.get(), on_sort_complete))
    btn_start.grid(row=0, column=1, padx=5)

    btn_visualize = tk.Button(controls_frame, text="Visualize Data (Matplotlib)",
                              command=lambda: visualize_matplotlib(load_data()))
    btn_visualize.grid(row=0, column=2, padx=5)

    btn_generate = tk.Button(controls_frame, text="Generate New Data",
                             command=lambda: generate_new_data(canvas))
    btn_generate.grid(row=0, column=3, padx=5)

    root.mainloop()

if __name__ == "__main__":
    main()
