scores = [("张三", 88), ("李四", 92), ("王五", 75), ("赵六", 92)]

ranked = sorted(scores,key=lambda x: x[1], reverse=True)
lines = [f"{i}. {name} {score}" for i, (name, score) in enumerate(ranked, start=1)]
print("\n".join(lines))

