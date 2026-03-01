import numpy as np
import multiprocessing as mp
import time

SIZE = 800

def multiply_row(args):
    row, B = args
    return np.dot(row, B)

if __name__ == "__main__":
    A = np.random.rand(SIZE, SIZE)
    B = np.random.rand(SIZE, SIZE)

    # ===== SERIAL =====
    start = time.time()
    result_serial = np.dot(A, B)
    end = time.time()
    print("Serial Time:", end - start)

    # ===== PARALLEL =====
    start = time.time()
    pool = mp.Pool(mp.cpu_count())
    result_parallel = pool.map(multiply_row, [(row, B) for row in A])
    pool.close()
    pool.join()
    end = time.time()
    print("Parallel Time:", end - start)