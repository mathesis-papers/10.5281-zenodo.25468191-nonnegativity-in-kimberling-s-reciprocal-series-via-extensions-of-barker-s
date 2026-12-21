import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen


def multiply(first, second, degree):
    product = [0] * (degree + 1)
    for first_index, first_value in enumerate(first):
        if first_value:
            for second_index, second_value in enumerate(second[:degree - first_index + 1]):
                product[first_index + second_index] += first_value * second_value
    return product


def polynomial(terms, degree):
    coefficients = [0] * (degree + 1)
    for index, value in terms.items():
        if index <= degree:
            coefficients[index] = value
    return coefficients


def reciprocal(denominator):
    assert denominator[0] == 1
    coefficients = [1]
    for index in range(1, len(denominator)):
        coefficients.append(-sum(denominator[offset] * coefficients[index - offset]
                                 for offset in range(1, index + 1)))
    return coefficients


def rational_coefficients(numerator, denominator, degree):
    assert denominator[0] == 1
    nonzero = [(index, value) for index, value in enumerate(denominator) if index and value]
    coefficients = []
    for index in range(degree + 1):
        value = numerator[index] if index < len(numerator) else 0
        value -= sum(weight * coefficients[index - offset]
                     for offset, weight in nonzero if offset <= index)
        coefficients.append(value)
    return coefficients


def limiting_denominator(even_parameter, degree):
    modulus = 2 * even_parameter + 1
    return [(-1) ** index * (((modulus - 2) * (index + 1) + modulus - 1) // modulus)
            for index in range(degree + 1)]


def floor_fraction(value):
    return value.numerator // value.denominator


def check_families(degree):
    for even_parameter in range(2, 21, 2):
        modulus = 2 * even_parameter + 1
        numerator = multiply([1, 2, 1], polynomial({0: 1, modulus: 1}, degree), degree)
        denominator = polynomial({0: 1, even_parameter: -1,
                                  even_parameter + 1: -1, 2 * even_parameter: -1}, degree)
        floor_coefficients = limiting_denominator(even_parameter, degree)
        assert multiply(floor_coefficients, numerator, degree) == denominator
        coefficients = rational_coefficients(numerator, denominator, degree)
        assert coefficients == reciprocal(floor_coefficients)
        assert min(coefficients) >= 0
        parameter = Fraction(modulus - 2, modulus) - Fraction(1, 2 * modulus * (degree + 1))
        actual = [(-1) ** index * floor_fraction(1 + (index + 1) * parameter)
                  for index in range(degree + 1)]
        assert actual == floor_coefficients
        for boundary in (0, 1, 2, 21, degree):
            parameter = Fraction(modulus - 2, modulus) - Fraction(1, 2 * modulus * (boundary + 1))
            for index in range(boundary + 1):
                assert (-1) ** index * floor_fraction(1 + (index + 1) * parameter) == floor_coefficients[index]
    for even_parameter in range(2, 21, 2):
        parameter = Fraction(even_parameter - 1, even_parameter)
        floor_coefficients = [(-1) ** index * floor_fraction(1 + (index + 1) * parameter)
                              for index in range(degree + 1)]
        numerator = multiply([1, 2, 1], polynomial({0: 1, even_parameter: -1}, degree), degree)
        denominator = polynomial({0: 1, even_parameter: -2, even_parameter + 1: -1}, degree)
        coefficients = rational_coefficients(numerator, denominator, degree)
        assert coefficients == reciprocal(floor_coefficients)
        assert min(coefficients) >= 0


def barker_expression(degree, exact_endpoint=False):
    factors = [[1, 2, 1], [1, -1, 1], [1, -1, 1, -1, 1, -1, 1],
               [1, 1, 0, -1, -1, 0, 1, 0, -1, -1, 0, 1, 1]]
    numerator = [1]
    for factor in factors:
        numerator = multiply(numerator, factor, degree)
    denominator = [(-1) ** index for index in range(20)]
    denominator[10] = 0
    if exact_endpoint:
        denominator += [1, 1]
    return numerator, denominator


def compute_sequences(degree):
    numerator = polynomial({0: 1, 1: 2, 2: 1, 21: 1, 22: 2, 23: 1}, degree)
    limit = rational_coefficients(numerator, polynomial({0: 1, 10: -1, 11: -1, 20: -1}, degree), degree)
    endpoint = rational_coefficients(numerator, polynomial({0: 1, 10: -1, 11: -1, 21: 2, 22: 1}, degree), degree)
    tenths_numerator = multiply([1, 2, 1], polynomial({0: 1, 10: -1}, degree), degree)
    tenths = rational_coefficients(tenths_numerator, polynomial({0: 1, 10: -2, 11: -1}, degree), degree)
    return {'A289923': limit, 'A289922': endpoint, 'A289921': tenths}


def check_main(degree):
    sequences = compute_sequences(degree)
    exact_denominator = [(-1) ** index * (1 + 19 * (index + 1) // 21)
                         for index in range(degree + 1)]
    assert reciprocal(exact_denominator) == sequences['A289922']
    assert sequences['A289922'][32] == -1
    assert all(value >= 0 for value in sequences['A289922'][:32])
    assert sequences['A289923'][69] == 0
    assert all(value > 0 for value in sequences['A289923'][70:])
    for index, value in enumerate(sequences['A289923']):
        represented = any(10 * count <= index <= 11 * count + 2
                          for count in range(index // 10 + 1))
        assert (value > 0) == represented
    for sequence, endpoint in [('A289923', False), ('A289922', True)]:
        numerator, denominator = barker_expression(degree, endpoint)
        assert rational_coefficients(numerator, denominator, degree) == sequences[sequence]
        target_numerator = polynomial({0: 1, 1: 2, 2: 1, 21: 1, 22: 2, 23: 1}, degree)
        target_denominator = polynomial({0: 1, 10: -1, 11: -1,
                                         **({21: 2, 22: 1} if endpoint else {20: -1})}, degree)
        assert multiply([1, 1], numerator, degree) == target_numerator
        assert multiply([1, 1], denominator, degree) == target_denominator
    degree = 2000
    parameter = Fraction(19, 21) - Fraction(1, 10**9)
    assert Fraction(1, 10**9) < Fraction(1, 21 * (degree + 1))
    denominator = [(-1) ** index * floor_fraction(1 + (index + 1) * parameter)
                   for index in range(degree + 1)]
    assert denominator == limiting_denominator(10, degree)


def table_comparison(folder, download):
    all_coefficients = compute_sequences(10000)
    result = {}
    for sequence, coefficients in all_coefficients.items():
        filename = 'b' + sequence[1:] + '.txt'
        path = folder / filename
        if download:
            folder.mkdir(parents=True, exist_ok=True)
            with urlopen('https://oeis.org/' + sequence + '/' + filename, timeout=60) as response:
                content = response.read(16 * 1024 * 1024 + 1)
            assert len(content) <= 16 * 1024 * 1024
            path.write_bytes(content)
        content = path.read_bytes()
        rows = {}
        for line in content.decode().splitlines():
            if line.strip() and not line.lstrip().startswith('#'):
                index, value = map(int, line.split())
                assert index not in rows
                rows[index] = value
        assert sorted(rows) == list(range(10001))
        assert all(coefficients[index] == value for index, value in rows.items())
        result[sequence] = {'indices': [0, 10000], 'terms': len(rows),
                            'source_url': 'https://oeis.org/' + sequence + '/' + filename,
                            'source_sha256': hashlib.sha256(content).hexdigest()}
    return result


def check_order(N):
    for m in range(2, 21, 2):
        b = reciprocal([(-1)**k * (k+1-k//m) for k in range(N+1)])
        support = [n <= (n//m)*(m+1)+2 for n in range(N+1)]
        assert [c > 0 for c in b] == support
        previous = None
        for d in range(2, 12):
            q = d*m+1
            u = [(-1)**k * (((q-d)*(k+1)+q-1)//q) for k in range(N+1)]
            a = reciprocal(u)
            Q = polynomial({0:1, **{j*m:-1 for j in range(1,d+1)},
                            **{j*m+1:-1 for j in range(1,d)}}, N)
            P = multiply([1,2,1], polynomial({0:1,q:1},N), N)
            assert a == rational_coefficients(P,Q,N)
            assert min(a) >= 0 and [c > 0 for c in a] == support
            if previous:
                last, L = previous
                target = [0]*(d*m)+[1,4,6,4,1]+[0]*(N-d*m-4)
                for seq,den in [(a,Q),(b,polynomial({0:1,m:-2,m+1:-1},N))]:
                    delta = [x-y for x,y in zip(seq,last)]
                    assert min(delta)==0 and delta.index(1)==d*m
                    assert multiply(multiply(L,den,N),delta,N) == target
            previous = a,Q
    j = min(next(t for t in range(s*10**9//21+1,s*10**9//21+22)
                 if (19*t-s)%21==0) for s in range(1,22))
    assert j == 47619064
    assert (19*j+20)//21 - floor_fraction(1+j*(Fraction(19,21)-Fraction(1,10**9))) == 1
    num = [1]
    for p in ([1,-1],[1,2,1],[1,-1,1,-1,1],[1]*5,[1,1]):
        num = multiply(num,p,N)
    assert num == multiply([1,2,1],polynomial({0:1,10:-1},N),N)
    assert multiply([1,1],[(-1)**i for i in range(10)]+[-1],N)==polynomial({0:1,10:-2,11:-1},N)


def main():
    if not __debug__:
        raise SystemExit('Enable Python assertions.')
    parser = argparse.ArgumentParser(description='Exact coefficient checks for reciprocal floor series.')
    parser.add_argument('--tables-dir', type=Path)
    parser.add_argument('--download-tables', action='store_true')
    arguments = parser.parse_args()
    assert not arguments.download_tables or arguments.tables_dir is not None
    degree = 400
    check_families(degree)
    check_main(degree)
    check_order(degree)
    result = {'comparison_and_support': {'even_m':[2,20],'d':[2,10],'indices':[0,degree]},
              'first_perturbation_difference': {'index':47619063,'value':-1,'residues':21},
              'barker_tenths_identity': True, 'arithmetic': 'exact integers and fractions; no rounding',
              'left_limit_family': {'even_m': [2, 20], 'indices': [0, degree]},
              'exact_parameter_family': {'even_v': [2, 20], 'indices': [0, degree]},
              'coefficientwise_stabilization': {'indices': [0, degree], 'offset': '1/(2*q*(N+1))'},
              'barker_generating_functions': {'entries': ['A289923', 'A289922'], 'indices': [0, degree],
                                               'polynomial_identity': 'numerator and denominator each multiplied by 1+x'},
              'fixed_perturbation': {'epsilon': '1/1000000000', 'indices': [0, 2000]},
              'exact_endpoint_first_negative': {'index': 32, 'value': -1},
              'positive_support': {'indices': [0, degree], 'last_zero': 69,
                                   'positive_from': 70, 'intervals': '[10*k,11*k+2] for integer k>=0'},
              'status': 'all exact checks passed'}
    if arguments.tables_dir:
        result['oeis_tables'] = table_comparison(arguments.tables_dir, arguments.download_tables)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
