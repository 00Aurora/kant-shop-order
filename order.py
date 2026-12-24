# 쇼핑몰 주문 처리기
# TODO를 1번부터 순서대로 채워 보세요. 자세한 설명은 문제.md에 있습니다.

products = {
    "키보드": {"price": 30000, "stock": 5},
    "마우스": {"price": 15000, "stock": 3},
    "모니터": {"price": 200000, "stock": 2},
    "이어폰": {"price": 50000, "stock": 4},
}

orders = [
    {"id": 1, "name": "철수", "items": {"키보드": 1, "마우스": 2}},
    {"id": 2, "name": "영희", "items": {"모니터": 1}},
    {"id": 3, "name": "민수", "items": {"마우스": 2, "이어폰": 1}},
    {"id": 4, "name": "철수", "items": {"이어폰": 2}},
    {"id": 5, "name": "지수", "items": {"모니터": 2, "키보드": 1}},
    {"id": 6, "name": "영희", "items": {"키보드": 2, "마우스": 1}},
]

print("=== 1. 주문별 금액 ===")
# TODO 1. 주문마다 금액(가격 x 수량의 합)을 구해 출력하세요.
for order in orders:
    sales = []

    for p, q in order["items"].items():
        price = products[p]["price"]
        sales = price * q
        # TODO: 상품별 금액을 total에 누적
    #print(f"{order['id']}번 주문: {sales:}원")

#print("=== 2. 할인 적용 ===")
# TODO 2. 주문 금액이 100,000원 이상이면 10% 할인한 금액을,
#         아니면 원래 금액을 출력하세요.
#     
    if sales >= 100000:
        sales = int(sales * 0.9)
        print(f"{order['id']}번 주문: {sales:}원 - 10% 할인되셨습니다.")
    else:
        print(f"{order['id']}번 주문: {sales:}원")

print("=== 3. 상품별 주문 수량 ===")
counts = {}  # 예: {"키보드": 4, ...}
# TODO 3. 상품별로 주문된 수량을 모두 더해 counts에 저장하고 출력하세요.
key_p = 0; mou_p = 0; mor_p = 0; ear_p = 0
for order in orders:
    for p,q in order["items"].items():
        if p == "키보드":
            key_p += q
        elif p == "마우스":
            mou_p += q
        elif p == "모니터":
            mor_p += q
        elif p == "이어폰":
            ear_p += q
counts["키보드"] = key_p ; counts["마우스"] = mou_p ;counts["모니터"] = mor_p ;counts["이어폰"] = mor_p
print(counts)


print("=== 4. 고객별 총 주문액 ===")
totals = {}  # 예: {"철수": 160000, ...}
# TODO 4. 고객별로 주문 금액(할인 전)을 모두 더해 totals에 저장하고 출력하세요.
a = 0 ; b = 0 ; c = 0 ; d = 0
for order in orders:
    if order["name"] == "철수":
        for p,q in order["items"].items():
            a += products[p]["price"] * q
        totals[order["name"]] = a
    elif order["name"] == "영희":
        for p,q in order["items"].items():
            b += products[p]["price"] * q
        totals[order["name"]] = b
    elif order["name"] == "민수":
        for p,q in order["items"].items():
            c += products[p]["price"] * q
        totals[order["name"]] = c
    elif order["name"] == "지수":
        for p,q in order["items"].items():
            d += products[p]["price"] * q
        totals[order["name"]] = d

print(totals)

print("=== 5. 주문액 순위 ===")
ranked = []  # 이미 순위를 출력한 고객 이름
# TODO 5. totals를 이용해 총 주문액이 큰 순서로 고객을 출력하세요.
for n,p in totals.items():
    ranked.append(p)

for l in range(len(ranked)+1):
    for i in range(len(ranked)):
        if i < len(ranked)-1:
            if ranked[i] < ranked[i+1]:
                ranked[i],ranked[i+1] = ranked[i+1], ranked[i]
#print(ranked)
for i in ranked:
    for n,p in totals.items():
        if i == p:
            ranked.append(n)
ranked = ranked[len(totals):]

for i in range(len(ranked)):
    print(f"{i+1}위 {ranked[i]}: {totals[ranked[i]]}원")

print("=== 6. 주문 처리 ===")
# TODO 6. 1번 주문부터 재고를 확인하며 처리하세요.
#         모든 상품의 재고가 충분하면 재고를 줄이고 "성공"을,
#         하나라도 부족하면 재고를 그대로 두고 "취소"를 출력하세요.

counts = {}  # 예: {"키보드": 4, ...}

for order in orders:
    for p,q in order["items"].items():
        if p == "키보드":
            products["키보드"]["stock"] -= q
            if products["키보드"]["stock"] <= 0 or products["마우스"]["stock"] <= 0 or products["모니터"]["stock"] <= 0 or products["이어폰"]["stock"] <= 0:
                    print("취소")
                    
            else:
                print("성공")
                print(f"oder_id {order["id"]}: 키보드{products["키보드"]["stock"]}개 남음")

        elif p == "마우스":
            products["마우스"]["stock"] -= q
            if products["키보드"]["stock"] <= 0 or products["마우스"]["stock"] <= 0 or products["모니터"]["stock"] <= 0 or products["이어폰"]["stock"] <= 0:
                    print("취소")
                    break
            else:
                print("성공")            
                print(f"oder_id {order["id"]}: 마우스{products["마우스"]["stock"]}개 남음")

        elif p == "모니터":
            products["모니터"]["stock"] -= q
            if products["키보드"]["stock"] <= 0 or products["마우스"]["stock"] <= 0 or products["모니터"]["stock"] <= 0 or products["이어폰"]["stock"] <= 0:
                    print("취소")
                    break
            else:
                print("성공")            
                print(f"oder_id {order["id"]}: 모니터{products["모니터"]["stock"]}개 남음")

        elif p == "이어폰":
            products["이어폰"]["stock"] -= q
            if products["키보드"]["stock"] <= 0 or products["마우스"]["stock"] <= 0 or products["모니터"]["stock"] <= 0 or products["이어폰"]["stock"] <= 0:
                    print("취소")
                    break
            else:
                print("성공")            
                print(f"oder_id {order["id"]}: 이어폰{products["이어폰"]["stock"]}개 남음")
    if products["키보드"]["stock"] <= 0 or products["마우스"]["stock"] <= 0 or products["모니터"]["stock"] <= 0 or products["이어폰"]["stock"] <= 0:
        break

#products[이름]의 stock


'''
- 모든 상품의 재고가 충분하면 재고를 줄이고 `성공`을 출력합니다.
- 하나라도 부족하면 **주문 전체를 취소**합니다. 재고는 줄어들면 안 됩니다.
- 힌트: 재고를 확인하는 for문과 재고를 줄이는 for문을 따로 만듭니다.'''

print("=== 7. 남은 재고 ===")



# TODO 7. 주문 처리가 끝난 뒤 상품별로 남은 재고를 출력하세요.
