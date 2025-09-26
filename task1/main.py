from task1.db_utils import show_all, find_by_name, update_age_by_name, add_features, delete_record, delete_all_records


if __name__ == '__main__':
    print('\nВиведення всіх записів із колекції:')
    print(show_all())

    print("\nПошук кота за ім'ям:")
    print(find_by_name('barsik'))

    print("\nОновити вік кота за ім'ям:")
    print(update_age_by_name('barsik', 5))

    print("\nдодати нову характеристику до списку features кота за ім'ям:")
    print(add_features('barsik', 'грайливий'))

    print("\nвидалення запису з колекції за ім'ям тварини:")
    print(delete_record('nata'))

    print("\nвидалення всіх записів із колекції:")
    print((delete_all_records()))
