from SimpleLangListener import SimpleLangListener
from SimpleLangParser import SimpleLangParser
from custom_types import IntType, FloatType, StringType, BoolType


class TypeCheckListener(SimpleLangListener):

  def __init__(self):
    self.errors = []
    self.types = {}

  def _is_numeric(self, value):
    return isinstance(value, (IntType, FloatType))

  def _is_bool(self, value):
    return isinstance(value, BoolType)

  def _same_type(self, left_type, right_type):
    return type(left_type) is type(right_type)

  def _get_child_type(self, ctx):
    return self.types.get(ctx)

  def enterMulDiv(self, ctx: SimpleLangParser.MulDivContext):
    pass

  def exitMulDiv(self, ctx: SimpleLangParser.MulDivContext):
    left_type = self._get_child_type(ctx.expr(0))
    right_type = self._get_child_type(ctx.expr(1))

    if left_type is None or right_type is None:
      self.types[ctx] = None
      return

    if ctx.op.text == '%':
      if isinstance(left_type, IntType) and isinstance(right_type, IntType):
        self.types[ctx] = IntType()
        return

      self.errors.append(f"Unsupported operand types for %: {left_type} and {right_type}")
      self.types[ctx] = None
      return

    if self._is_numeric(left_type) and self._is_numeric(right_type):
      self.types[ctx] = FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()
      return

    self.errors.append(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")
    self.types[ctx] = None

  def enterAddSub(self, ctx: SimpleLangParser.AddSubContext):
    pass

  def exitAddSub(self, ctx: SimpleLangParser.AddSubContext):
    left_type = self._get_child_type(ctx.expr(0))
    right_type = self._get_child_type(ctx.expr(1))

    if left_type is None or right_type is None:
      self.types[ctx] = None
      return

    if self._is_numeric(left_type) and self._is_numeric(right_type):
      self.types[ctx] = FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()
      return

    self.errors.append(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")
    self.types[ctx] = None

  def enterCompare(self, ctx: SimpleLangParser.CompareContext):
    pass

  def exitCompare(self, ctx: SimpleLangParser.CompareContext):
    left_type = self._get_child_type(ctx.expr(0))
    right_type = self._get_child_type(ctx.expr(1))

    if left_type is None or right_type is None:
      self.types[ctx] = None
      return

    if self._same_type(left_type, right_type) or (self._is_numeric(left_type) and self._is_numeric(right_type)):
      self.types[ctx] = BoolType()
      return

    self.errors.append(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")
    self.types[ctx] = None

  def enterLogic(self, ctx: SimpleLangParser.LogicContext):
    pass

  def exitLogic(self, ctx: SimpleLangParser.LogicContext):
    left_type = self._get_child_type(ctx.expr(0))
    right_type = self._get_child_type(ctx.expr(1))

    if self._is_bool(left_type) and self._is_bool(right_type):
      self.types[ctx] = BoolType()
      return

    self.errors.append(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")
    self.types[ctx] = None

  def enterInt(self, ctx: SimpleLangParser.IntContext):
    self.types[ctx] = IntType()

  def enterFloat(self, ctx: SimpleLangParser.FloatContext):
    self.types[ctx] = FloatType()

  def enterString(self, ctx: SimpleLangParser.StringContext):
    self.types[ctx] = StringType()

  def enterBool(self, ctx: SimpleLangParser.BoolContext):
    self.types[ctx] = BoolType()

  def enterParens(self, ctx: SimpleLangParser.ParensContext):
    pass

  def exitParens(self, ctx: SimpleLangParser.ParensContext):
    self.types[ctx] = self._get_child_type(ctx.expr())
