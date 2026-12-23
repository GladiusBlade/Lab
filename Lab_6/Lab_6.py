import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt

#Загружаем пользователей
def load_users_data():
    tree = ET.parse('users.xml')
    root = tree.getroot()

    users = []

    for item in root.findall('user'):
        user = {
            'user_id': int(item.find('user_id').text),
            'name': item.find('name').text,
            'age': int(item.find('age').text),
            'weight': int(item.find('weight').text),
            'fitness_level': item.find('fitness_level').text
        }

        users.append(user)

    return users

#Загружаем тренировки
def load_workouts_data():
    tree = ET.parse('workouts.xml')
    root = tree.getroot()
    workouts = []

    for item in root.findall('workout'):
        workout = {
            'workout_id': int(item.find('workout_id').text),
            'user_id': int(item.find('user_id').text),
            'date': item.find('date').text,
            'type': item.find('type').text,
            'duration': int(item.find('duration').text),
            'distance': float(item.find('distance').text),
            'calories': int(item.find('calories').text),
            'avg_heart_rate': int(item.find('avg_heart_rate').text),
            'intensity': item.find('intensity').text
        }

        workouts.append(workout)

    return workouts

#Общая статистика
def get_stats(users, workouts):
    calories = 0
    duration = 0
    distance = 0
    for w in workouts:
        calories += w['calories']
        duration += w['duration']
        distance += w['distance']

    print('\nОБЩАЯ СТАТИСТИКА')
    print('Всего тренировок:', len(workouts))
    print('Всего пользователей:', len(users))
    print('Сожжено калорий:', calories)
    print('Общее время:', round(duration / 60, 1), 'часов')
    print('Пройдено дистанции:', round(distance, 1), 'км')

#Считаем данные каждого пользователя
def analyze_user_activity(users, workouts):
    print('\nТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ')
    results = []

    for user in users:
        count = 0
        calories = 0
        duration = 0

        for w in workouts:
            if w['user_id'] == user['user_id']:
                count += 1
                calories += w['calories']
                duration += w['duration']

        results.append({
            'name': user['name'],
            'level': user['fitness_level'],
            'count': count,
            'calories': calories,
            'hours': duration / 60
        })

    results.sort(key=lambda x: x['count'], reverse=True)

    for i in range(min(3, len(results))):
        u = results[i]
        print(i + 1, u['name'], '(' + u['level'] + ')')
        print('Тренировок:', u['count'])
        print('Калорий:', u['calories'])
        print('Время:', round(u['hours'], 1), 'часов')

#Анализ типов тренировок
def analyze_workout_types(workouts):
    print('\nРАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК')
    types = []

    for w in workouts:
        if w['type'] not in types:
            types.append(w['type'])

    for t in types:
        count = 0
        duration = 0
        calories = 0

        for w in workouts:
            if w['type'] == t:
                count += 1
                duration += w['duration']
                calories += w['calories']

        percent = count / len(workouts) * 100

        print(t + ':', count, 'тренировок',
            '(' + str(round(percent, 1)) + '%)')
        print('Средняя длительность:', round(duration / count), 'мин')
        print('Средние калории:', round(calories / count), 'ккал')

#Ищем тренировки по имени
def find_user_workouts(users, workouts, user_name):
    user_id = None
    for u in users:
        if u['name'].lower() == user_name.lower():
            user_id = u['user_id']

    result = []

    for w in workouts:
        if w['user_id'] == user_id:
            result.append(w)

    return result
#Подробный анализ пользователя
def analyze_user(user, workouts):
    calories = 0
    duration = 0
    distance = 0
    types = {}
    for w in workouts:
        calories += w['calories']
        duration += w['duration']
        distance += w['distance']

        if w['type'] not in types:
            types[w['type']] = 0

        types[w['type']] += 1

    print('\nДЕТАЛЬНЫЙ АНАЛИЗ:', user['name'])
    print('Возраст:', user['age'])
    print('Вес:', user['weight'], 'кг')
    print('Уровень:', user['fitness_level'])
    print('Тренировок:', len(workouts))
    print('Сожжено калорий:', calories)
    print('Общее время:', round(duration / 60, 1), 'часов')
    print('Пройдено дистанции:', round(distance, 1), 'км')

    if len(workouts) > 0:
        print('Средние калории за тренировку:',
            round(calories / len(workouts)))

        favorite = max(types, key=types.get)
        print('Любимый тип тренировки:', favorite)

#Диаграммы
def show_diagrams(users, workouts):
    types = []
    type_counts = []
    for w in workouts:
        if w['type'] not in types:
            types.append(w['type'])
            type_counts.append(0)

        type_counts[types.index(w['type'])] += 1

    # 1. Круговая диаграмма
    plt.figure()
    plt.pie(type_counts, labels=types, autopct='%1.1f%%')
    plt.title('Типы тренировок')
    plt.show()

    # Подсчитываем данные пользователей
    names = []
    counts = []
    calories_list = []

    for u in users:
        count = 0
        calories = 0

        for w in workouts:
            if w['user_id'] == u['user_id']:
                count += 1
                calories += w['calories']

        names.append(u['name'])
        counts.append(count)
        calories_list.append(calories)

    # 2. Активность пользователей
    plt.figure()
    plt.bar(names, counts)
    plt.title('Активность пользователей')
    plt.xlabel('Пользователи')
    plt.ylabel('Количество тренировок')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 3. Эффективность тренировок
    efficiency = []

    for t in types:
        total_calories = 0
        total_duration = 0

        for w in workouts:
            if w['type'] == t:
                total_calories += w['calories']
                total_duration += w['duration']

        efficiency.append(total_calories / total_duration)

    plt.figure()
    plt.bar(types, efficiency)
    plt.title('Эффективность тренировок')
    plt.xlabel('Тип тренировки')
    plt.ylabel('Калории за минуту')
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

    # 4. Сравнение пользователей по калориям
    plt.figure()
    plt.bar(names, calories_list)
    plt.title('Калории пользователей')
    plt.xlabel('Пользователи')
    plt.ylabel('Сожжено калорий')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

#Запуск программы
users = load_users_data()
workouts = load_workouts_data()
get_stats(users, workouts)
analyze_user_activity(users, workouts)
analyze_workout_types(workouts)
name = input('\nВведите имя пользователя: ')
found_user = None
for u in users:
    if u['name'].lower() == name.lower():
        found_user = u
        
    if found_user is not None:
        user_workouts = find_user_workouts(users, workouts, name)
        analyze_user(found_user, user_workouts)

    else:
        print('Пользователь не найден')

show_diagrams(users, workouts)