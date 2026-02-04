# I have no Ideia of what I'm doing and this is not efficient ATT ALL!
# the goal of this code is to not use modules and still create an encription script


# random:
seed = id(object())
def randomInt(minimo=0, maximo=100):

    global seed

    a = 1664525
    c = 1013904223
    m = 2**32

    seed = (a * seed + c) % m

    return minimo + (seed % (maximo - minimo + 1))


def randomChars(n):
    t = ''
    for i in range(n):
        i = randomInt(33, 126)
        t += chr(i)
    return t
# seed:


def makeSeed(string):
    fs = []
    for char in string:
        byte_bits = binaryL(ord(char))
        fs.extend(byte_bits)
    return fs


def setSeed(s, password):
    final_seed_bits = []
    if s == password:
        f_display = ''
        for _ in range(10):
            r = randomSeed()
            f_display += toString(toInt(r))
            final_seed_bits.extend(r) 
        print(f'Random Seed: {f_display}')
    else:
        final_seed_bits = makeSeed(s)
        print(f"Seed bits: {final_seed_bits}")
    return final_seed_bits

#I felt like overcomplicating things a bit, but its way better to use the randomChars function
def randomSeed():
    
    while True:
      rl = []
      for i in range(8):   #a byte = 8 bits but you know that 
          
          l = [0, 1]
          index = randomInt(0, 100)
          index = index % len(l)
          num = l[index]
          rl.append(num)
      if toInt(rl) > 35:
        break
      print('didnt work 1st time')
    return rl

# conversion:


def binaryL(n):
    b_str = bin(n)[2:].zfill(8)
    return [int(bit) for bit in b_str]


def toInt(l):
    r = ''
    for v in l:
        r += str(v)
    return int(r)


def toString(num):
    return chr(int(str(num), 2))


def getEncString(l):
    f = ''
    for i in l:
        f += toString(toInt(i))
    return f
# encription/decription:


def encript(string, seed_list, times):
    for _ in range(times):
        resultado_final = []
        seedBit = 0
        for char in string:
            bits = binaryL(ord(char))
            enc_bits = []

            for j in range(len(bits)):
                soma = bits[j] + seed_list[seedBit % len(seed_list)]

                if soma == 2 or soma == 0:
                    enc_bits.append(0)
                else:
                    enc_bits.append(1)
                seedBit += 1
            resultado_final.append(enc_bits)

    return resultado_final


def decript(string, seed, t):
    for _ in range(t):
        final = ''
        seedBit = 0
        for byte in string:

            decByte = []


            for j in range(len(byte)):
                soma = byte[j] + seed[seedBit % len(seed)]

                if soma == 2 or soma == 0:
                    decByte.append(0)
                else:
                    decByte.append(1)
                seedBit += 1
            final += toString(toInt(decByte))

    return final


def clear():
    print("\033[H\033[J", end="")


def main():
    clear()
    t = 1

    password = 'rand'

    s = input(f'seed (type {password} for random seed generator)>> ')

    s = setSeed(s, password)

    msg = input('Message >> ')
    enc = encript(msg, s, t)

    show_chars = input('See encrypted characters? (y/n) > ').lower()
    show_bytes = input('See bytes? (y/n) > ').lower()

    if show_bytes == 'y':
        print('\nEncrypted bytes:')
        print(enc)

    if show_chars == 'y':
        try:
            raw_string = getEncString(enc)
            safe_string = raw_string.encode('utf-8', 'replace').decode('utf-8')

            print('\n' + '='*20)
            print(f'Encrypted characters: {safe_string}')
            print('='*20 + '\n')
        except UnicodeEncodeError:
            print('\n' + '!'*33)
            print('Error: Display encoding failure.')
            print('!'*33 + '\n')

    if input('See decrypted message? (y/n) > ').lower() == 'y':
        decrypted = decript(enc, s, t)
        print(f'\nResult: {decrypted}')


if __name__ == '__main__':
    main()


