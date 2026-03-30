from collections import deque
import time
import random
import matplotlib.pyplot as plt

# 1. Класс Queue
class Queue:
    def __init__(self):
        self.items = deque()
    
    def enqueue(self, item):
        """Добавляет элемент в конец очереди"""
        self.items.append(item)
    
    def dequeue(self):
        """Удаляет и возвращает элемент с начала очереди"""
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items.popleft()
    
    def peek(self):
        """Возвращает первый элемент без удаления"""
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items[0]
    
    def is_empty(self):
        """Проверяет, пуста ли очередь"""
        return len(self.items) == 0
    
    def size(self):
        """Возвращает размер очереди"""
        return len(self.items)

# Тест класса
queue = Queue()
queue.enqueue("Задача 1")
queue.enqueue("Задача 2")
print(f"Размер очереди: {queue.size()}")
print(f"Первый элемент: {queue.peek()}")
print(f"Извлечен: {queue.dequeue()}")
print(f"Пуста ли очередь: {queue.is_empty()}")  

# 2. Процесс обработки задач
def simulate_task_queue():
    """Моделирует обработку задач в очереди."""
    queue = Queue()
    
    tasks = [
        ("Загрузка сайта", 2),# название, время выполнения
        ("Обработка запроса", 1),
        ("Сохранение данных", 4),
        ("Отправка ответа", 3)
    ]
    
    current_time = 0
    # Добавляем задачи в очередь
    for task_name, duration in tasks:
        queue.enqueue((task_name, duration))
        print(f"Время {current_time}: Добавлена задача '{task_name}'")
    
    # Обрабатываем задачи
    while not queue.is_empty():
        task = queue.peek()
        task_name, duration = task
        current_time += duration
        queue.dequeue()
        print(f"Время {current_time}: Завершена задача '{task_name}' (длительность: {duration}с)")
    print(f"Всего времени на обработку: {current_time}с")

simulate_task_queue()

# 3. Сортировка слиянием (MergeSort)
def merge_sort(arr):
    """Сортировка слиянием."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Пример
unsorted = [58, 44, 25, 8, 22, 11, 90]
print(merge_sort(unsorted))

# 4. Анализ времени
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

sizes = [10, 100, 1000]
results = {'MergeSort': [], 'Bubble': []}

for size in sizes:
    test_data = [random.randint(0, 10000) for _ in range(size)]
    
    # MergeSort
    data1 = test_data.copy()
    start = time.time()
    merge_sort(data1)
    results['MergeSort'].append(time.time() - start)
    
    # Bubble Sort
    data2 = test_data.copy()
    start = time.time()
    bubble_sort(data2)
    results['Bubble'].append(time.time() - start)

print("Результаты (секунды):")
for i, size in enumerate(sizes):
    print(f"n={size:5d}: MergeSort={results['MergeSort'][i]:.6f}, "
          f"Bubble={results['Bubble'][i]:.6f}")
    
 # График
plt.figure(figsize=(10, 6))
plt.plot(sizes, results['MergeSort'], 'b-o', label='MergeSort', linewidth=2)
plt.plot(sizes, results['Bubble'], 'r-o', label='Bubble Sort', linewidth=2)
plt.xlabel('Размер списка')
plt.ylabel('Время (сек)')
plt.title('Сравнение времени сортировки')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('график_сортировки.png')
plt.show()  