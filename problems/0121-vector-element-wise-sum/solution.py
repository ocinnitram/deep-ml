def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
	# Return the element-wise sum of vectors 'a' and 'b'.
	if len(a) != len(b):
		return -1

	out = []
	for i in range(len(a)):
		out.append(a[i]+b[i])
	# If vectors have different lengths, return -1.
	return out