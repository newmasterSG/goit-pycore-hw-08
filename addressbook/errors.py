from functools import wraps

def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError as e:
            return str(e) if str(e) else "No such contact in the address book."
        except ValueError as e:
            msg = str(e)
            replacements = {
                "not enough values to unpack": "Not enough arguments.",
                "too many values to unpack": "Too many arguments.",
            }
            for needle, human in replacements.items():
                if needle in msg:
                    return human
            return msg
        except AttributeError:
            return "No such contact in the address book."
        except Exception:
            return "An unexpected error occurred. Please try again."
    return inner