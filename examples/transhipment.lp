\ Simple Transshipment Problem
\ Nodes:
\ S1, S2: supply nodes
\ T1: transshipment node
\ D1, D2: demand nodes

Minimize
 obj: 2*x_S1_T1 + 4*x_S1_D1 + 5*x_S1_D2
      + 3*x_S2_T1 + 2*x_S2_D1 + 3*x_S2_D2
      + 1*x_T1_D1 + 2*x_T1_D2

Subject To
 \ Supply constraints
 supply_S1: x_S1_T1 + x_S1_D1 + x_S1_D2 <= 100
 supply_S2: x_S2_T1 + x_S2_D1 + x_S2_D2 <= 150

 \ Demand constraints
 demand_D1: x_S1_D1 + x_S2_D1 + x_T1_D1 >= 80
 demand_D2: x_S1_D2 + x_S2_D2 + x_T1_D2 >= 120

 \ Transshipment flow balance
 trans_T1: x_S1_T1 + x_S2_T1 - x_T1_D1 - x_T1_D2 = 0

Bounds
 x_S1_T1 >= 0
 x_S1_D1 >= 0
 x_S1_D2 >= 0
 x_S2_T1 >= 0
 x_S2_D1 >= 0
 x_S2_D2 >= 0
 x_T1_D1 >= 0
 x_T1_D2 >= 0

End
