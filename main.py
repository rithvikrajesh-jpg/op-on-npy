import numpy as np


def demo_operations():
	# create two arrays
	a = np.arange(1, 7).reshape(2, 3)
	b = np.array([[610, 520, 30], [40, 150, 60]])

	# elementwise addition
	c = a + b

	# matrix multiplication (2x3) dot (3x2) -> (2x2)
	dot = a.dot(b.T)

	# column-wise mean of the sum
	mean_cols = c.mean(axis=0)

	return {
		'a': a,
		'b': b,
		'sum': c,
		'dot': dot,
		'mean_cols': mean_cols,
	}


if __name__ == '__main__':
	results = demo_operations()
	for name, val in results.items():
		print(f"--- {name} ---")
		print(val)

