class Base:
    def process(self, text):
        return text.strip()

class Lower(Base):
    def process(self, text):
        return super().process(text).lower()

class Exclaim(Lower):
    def process(self, text):
        return super().process(text) + "!"

print(Exclaim().process("  HELLO  "))