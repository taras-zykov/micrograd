from engine import Value
from trace_graph import draw_dot

def main():
    a = Value(2.0)
    b = Value(-3.0)
    c = Value(10.0)

    e = a*b + c 

    print(e)
    draw_dot(e)




if __name__ == "__main__":
    main()
