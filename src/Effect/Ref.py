# pypurs: raw
class _Ref:
    __slots__ = ("value",)

    def __init__(self, value):
        self.value = value


def _new(val):
    def _eff():
        return _Ref(val)

    return _eff


def newWithSelf(f):
    def _eff():
        ref = _Ref(None)
        ref.value = f(ref)
        return ref

    return _eff


def read(ref):
    def _eff():
        return ref.value

    return _eff


def modifyImpl(f):
    def _g(ref):
        def _eff():
            t = f(ref.value)
            ref.value = t["state"]
            return t["value"]

        return _eff

    return _g


def write(val):
    def _g(ref):
        def _eff():
            ref.value = val

        return _eff

    return _g
