"""
商品类练习。

属性：
1. 商品编号
2. 商品名称
3. 单价
4. 库存

方法：
1. 显示商品信息
2. 增加库存
3. 减少库存
"""

class Product:
    """表示库存系统中的一种商品。"""

    def __init__(self, product_id, name, price, stock):
        """初始化商品对象。"""
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def show_info(self):
        """显示当前商品的信息。"""
    
        print(
            f"编号：{self.product_id},"
            f"名称：{self.name},"
            f"价格：{self.price},"
            f"库存：{self.stock}"
        )

    def increase_stock(self,number):
        """增加商品库存。"""
        if number <= 0:
            print("增加的库存必须大于0")
            return
        self.stock += number
        print(
            f"商品“{self.name}”库存增加 {number}，"
            f"当前库存为 {self.stock}。"
        )
        return True

    def decrease_stock(self,number):
        """减少商品库存。"""
        if number <= 0:
            print("减少的库存必须大于0")
            return
        if self.stock < number:
            print("要减少的库存超过了现有库存")
            return
        self.stock -= number
        print(
            f"商品“{self.name}”库存减少 {number}，"
            f"当前库存为 {self.stock}。"
         )
        return True

def main():
    product1 = Product(1,"薯片",5,200)
    product2 = Product(2,"辣条",1,1000)

    print("===== 初始商品信息 =====")
    product1.show_info()
    product2.show_info()

    print("==== 增加商品库存 ====")
    product1.increase_stock(200)
    product1.show_info()

    print("==== 减少商品库存 ====")
    product2.decrease_stock(100)
    product2.show_info()

    print("==== 减少商品库存超过上限 ====")
    product2.decrease_stock(1100)
    product2.show_info()

if __name__ == "__main__":
    main()
    