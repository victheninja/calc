import math

def calc_bin(n):
    def get_bit_length(n):
        if n:
            n_bits = math.log2(n)
            if str(n_bits).split(".")[1] == "0":
                return int(n_bits) + 1
            else:
                return math.ceil(n_bits)
        return 1
        
    def evaluate(n, bit_pos):
        max_value = 2 ** bit_pos if bit_pos > 0 else 1
        if n >= max_value:
            result = n - max_value
            if result > 0:
                return result
            return True
        return False

    bits = []
    length = get_bit_length(n)
    bit_map = sorted(list(i for i in range(0, length)), reverse=True)
    for bit_pos in bit_map:
        result = evaluate(n, bit_pos)
        
        if isinstance(result, bool):
            if result:
                n = 0
            _bin = int(result)

        else:
            n = result
            _bin = 1
            
        bits.append(_bin)
    binary = "".join(str(bit) for bit in bits)
    return binary