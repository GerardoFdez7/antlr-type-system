from SimpleLangParser import SimpleLangParser
from SimpleLangVisitor import SimpleLangVisitor
from custom_types import IntType, FloatType, StringType, BoolType


class TypeCheckVisitor(SimpleLangVisitor):
  def _is_numeric(self, value):
    return isinstance(value, (IntType, FloatType))

  def _is_bool(self, value):
    return isinstance(value, BoolType)

  def _same_type(self, left_type, right_type):
    return type(left_type) is type(right_type)

  def visitMulDiv(self, ctx: SimpleLangParser.MulDivContext):
    left_type = self.visit(ctx.expr(0))
    right_type = self.visit(ctx.expr(1))

    if ctx.op.text == '%':
      if isinstance(left_type, IntType) and isinstance(right_type, IntType):
        return IntType()
      raise TypeError(f"Unsupported operand types for %: {left_type} and {right_type}")

    if self._is_numeric(left_type) and self._is_numeric(right_type):
      return FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()
    raise TypeError(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")

  def visitAddSub(self, ctx: SimpleLangParser.AddSubContext):
    left_type = self.visit(ctx.expr(0))
    right_type = self.visit(ctx.expr(1))

    if self._is_numeric(left_type) and self._is_numeric(right_type):
      return FloatType() if isinstance(left_type, FloatType) or isinstance(right_type, FloatType) else IntType()
    raise TypeError(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")

  def visitCompare(self, ctx: SimpleLangParser.CompareContext):
    left_type = self.visit(ctx.expr(0))
    right_type = self.visit(ctx.expr(1))

    if left_type is None or right_type is None:
      raise TypeError(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")

    if self._same_type(left_type, right_type) or (self._is_numeric(left_type) and self._is_numeric(right_type)):
      return BoolType()
    raise TypeError(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")

  def visitLogic(self, ctx: SimpleLangParser.LogicContext):
    left_type = self.visit(ctx.expr(0))
    right_type = self.visit(ctx.expr(1))

    if self._is_bool(left_type) and self._is_bool(right_type):
      return BoolType()
    raise TypeError(f"Unsupported operand types for {ctx.op.text}: {left_type} and {right_type}")

  def visitInt(self, ctx: SimpleLangParser.IntContext):
    return IntType()

  def visitFloat(self, ctx: SimpleLangParser.FloatContext):
    return FloatType()

  def visitString(self, ctx: SimpleLangParser.StringContext):
    return StringType()

  def visitBool(self, ctx: SimpleLangParser.BoolContext):
    return BoolType()

  def visitParens(self, ctx: SimpleLangParser.ParensContext):
    return self.visit(ctx.expr())
