from operator import indexOf


def custom_encoder(str):
    result = []
    reference_string = 'abcdefghijklmnopqrstuvwxyz'
    for char in str.lower():
        if char in reference_string:
            result.append(indexOf(reference_string, char))
        else:
            result.append(-1)

    return result

# print(custom_encoder("hello world"))