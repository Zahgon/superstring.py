SUPERSTRING_MINIMAL_LENGTH = 48


class SuperStringBase(object):
    def length(self):
        pass

    def lower(self):
        pass

    def upper(self):
        pass

    def character_at(self, index):
        pass

    def split(self, separator=" "):
        pass

    def substring(self, start_index, end_index=None):
        pass

    def strip(self):
        pass

    def to_printable(self, start_index=None, end_index=None):
        pass

    def __len__(self):
        return self.length()

    def __add__(self, right):
        if not issubclass(type(right), SuperStringBase):
            right = SuperString(str(right))
        return SuperStringConcatenation(self, right)

    def __str__(self):
        return self.to_printable()

    def __getitem__(self, key):
        if isinstance(key, slice):
            start = key.start if key.start >= 0 else self.length() + key.start
            stop = key.stop if key.stop >= 0 else self.length() + key.stop
            return self.substring(start, end_index=stop)
        return self.character_at(key)


class SuperString(SuperStringBase):
    def __init__(self, content):
        self._content = content

    def length(self):
        pass

    def character_at(self, index):
        pass

    def to_printable(self, start_index=None, end_index=None):
        pass


class SuperStringConcatenation(SuperStringBase):
    def __init__(self, left, right):
        self._left = left
        self._right = right

    def length(self):
        pass

    def character_at(self, index):
        pass

    def to_printable(self, start_index=None, end_index=None):
        pass


class SuperStringSubstring(SuperStringBase):
    def __init__(self, base, start_index, end_index):
        self._base = base
        self._start_index = start_index
        self._end_index = end_index

    def length(self):
        pass

    def character_at(self, index):
        pass

    def substring(self, start_index, end_index=None):
        pass

    def to_printable(self, start_index=None, end_index=None):
        pass


class SuperStringLower(SuperStringBase):
    def __init__(self, base):
        self._base = base

    def lower(self):
        pass

    def upper(self):
        pass

    def length(self):
        pass

    def character_at(self, index):
        pass

    def to_printable(self, start_index=None, end_index=None):
        pass


class SuperStringUpper(SuperStringBase):
    def __init__(self, base):
        self._base = base

    def lower(self):
        pass

    def upper(self):
        pass

    def length(self):
        pass

    def character_at(self, index):
        pass

    def to_printable(self, start_index=None, end_index=None):
        pass
