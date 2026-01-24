Minimize
  2 x_A_B + 3 x_B_C + 10 x_A_C
Subject To
  NodeA: x_A_B + x_A_C = 100
  NodeB: x_A_B - x_B_C = 0
  NodeC: x_A_C + x_B_C = 100
Bounds
  x_A_B >= 0
  x_B_C >= 0
  x_A_C >= 0
End
