from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict

app = FastAPI()

# 允许前端跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 模拟商品数据（含春节标签）
PRODUCTS = [
    {"sku_id": "1", "name": "吉祥车厘子礼盒", "category": "礼盒"},
    {"sku_id": "2", "name": "三文鱼刺身", "category": "生鲜"},
    {"sku_id": "3", "name": "红色年糕礼盒", "category": "礼盒"},
    {"sku_id": "4", "name": "有机蔬菜组合", "category": "生鲜"},
]

@app.get("/recommend")
def recommend(user_id: str):
    # 春节规则：礼盒类商品权重 x1.5
    scored = []
    for p in PRODUCTS:
        score = 1.0
        if p["category"] == "礼盒":
            score *= 1.5  # 春节加权
        scored.append({**p, "score": score, "reason": "春节热销" if p["category"]=="礼盒" else "常规推荐"})
    
    # 按分数排序
    scored.sort(key=lambda x: x["score"], reverse=True)
    
    # 返回前2个
    return [{"sku_id": item["sku_id"], "name": item["name"], "reason": item["reason"]} for item in scored[:2]]
