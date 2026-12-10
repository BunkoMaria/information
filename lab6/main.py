from decorator import capitalize_decorator


@capitalize_decorator
def get_text():
    return "hello, my name is maria"


def main():
    text = get_text()
    print(text)


if __name__ == "__main__":
    main()
