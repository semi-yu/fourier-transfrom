import cmath
import time
import random
from transform import fft

tolerance = {'rel_tol': 1e-09, 'abs_tol': 1e-09}
totalt = 1

def validate(transform, signal, answers):
    global totalt
    result = transform(signal)
    
    # zip은 0번 인덱스부터 순차적으로 비교하므로, 어떤 인덱스에서 실패했는지 알 수 있도록 i를 추가합니다.
    for i, (res, ans) in enumerate(zip(result, answers)):
        assert cmath.isclose(res, ans, **tolerance), f"testcase [#{totalt}] failed at index {i}! = F({res}) = {ans}"
    
    totalt += 1

validate(fft, [1, 1], [2+0j, 0+0j])
validate(fft, [1, -1], [0+0j, 2+0j])
validate(fft, [1, 0], [1+0j, 1+0j])
validate(fft, [3, 4], [7+0j, -1+0j])
validate(fft, [1+2j, 3-1j], [4+1j, -2+3j])

# 1. 직류(DC) 신호 테스트
validate(fft, [1, 1, 1, 1], [4+0j, 0+0j, 0+0j, 0+0j])

# 2. 나이퀴스트 주파수 신호 테스트
validate(fft, [1, -1, 1, -1], [0+0j, 0+0j, 4+0j, 0+0j])

# 3. 1주기 코사인 파형 테스트
validate(fft, [1, 0, -1, 0], [0+0j, 2+0j, 0+0j, 2+0j])

# 4. 단위 임펄스 신호 테스트
validate(fft, [1, 0, 0, 0], [1+0j, 1+0j, 1+0j, 1+0j])

# 5. 비대칭 실수 배열 테스트
validate(fft, [1, 2, 3, 4], [10+0j, -2+2j, -2+0j, -2-2j])

# --- 길이 8 ---
validate(fft, [1] * 8, [8+0j] + [0+0j] * 7)
validate(fft, [1] + [0] * 7, [1+0j] * 8)

# --- 길이 16 ---
validate(fft, [1, -1] * 8, [0+0j] * 8 + [16+0j] + [0+0j] * 7)
# 이전 테스트에서 4개의 원소만 넣었으나, zip은 0번부터 순차 비교하므로 길이 16의 전체 배열을 제공해야 합니다.
validate(fft, [1] * 16, [16+0j] + [0+0j] * 15)

# --- 길이 32 ---
# 시프트된 임펄스의 전체 주파수 배열을 동적으로 생성하여 비교합니다.
validate(fft, [0, 1] + [0] * 30, [cmath.exp(-2j * cmath.pi * k / 32) for k in range(32)])
validate(fft, [1, -1] * 16, [0+0j] * 16 + [32+0j] + [0+0j] * 15)

# --- 길이 1024 ---
validate(fft, [1] * 1024, [1024+0j] + [0+0j] * 1023)
validate(fft, [1, -1] * 512, [0+0j] * 512 + [1024+0j] + [0+0j] * 511)


def test_time_complexity(transform):
    sizes = [1024, 2048, 4096, 8192, 16384]
    times = []

    for N in sizes:
        signal = [random.random() for _ in range(N)]
        
        start = time.perf_counter()
        transformed = transform(signal)
        end = time.perf_counter()
        
        times.append(end - start)
    
    ratio_1 = times[1] / times[0]
    ratio_2 = times[2] / times[1]
    ratio_3 = times[3] / times[2]
    ratio_4 = times[4] / times[3]

    print(f"N={sizes[0]:<5} 소요 시간: {times[0]:.6f}초")
    print(f"N={sizes[1]:<5} 소요 시간: {times[1]:.6f}초 (배율: {ratio_1:.2f})")
    print(f"N={sizes[2]:<5} 소요 시간: {times[2]:.6f}초 (배율: {ratio_2:.2f})")
    print(f"N={sizes[3]:<5} 소요 시간: {times[3]:.6f}초 (배율: {ratio_3:.2f})")
    print(f"N={sizes[4]:<5} 소요 시간: {times[4]:.6f}초 (배율: {ratio_4:.2f})")

    assert ratio_1 < 3.0, f"검증 실패 (N={sizes[0]}->{sizes[1]}): 배율 {ratio_1:.2f}"
    assert ratio_2 < 3.0, f"검증 실패 (N={sizes[1]}->{sizes[2]}): 배율 {ratio_2:.2f}"
    assert ratio_3 < 3.0, f"검증 실패 (N={sizes[2]}->{sizes[3]}): 배율 {ratio_3:.2f}"
    assert ratio_4 < 3.0, f"검증 실패 (N={sizes[3]}->{sizes[4]}): 배율 {ratio_4:.2f}"
    
    print("O(N log N) 시간 복잡도 검증을 통과했습니다.")

test_time_complexity(fft)