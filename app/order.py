from fastapi import APIRouter, HTTPException
from crud import *
from database import cursor

router = APIRouter()

# ===================== PLACE ORDER =====================
@router.post("/orders")
def place_order(user_id: int):
    try:
        # Validation
        if user_id <= 0:
            raise HTTPException(status_code=400, detail="Invalid user ID")

        cart = get_or_create_cart(user_id)
        cart_items = get_cart_items(user_id)

       

        # Check if cart is empty
        if not cart_items:
            raise HTTPException(status_code=400, detail="Cart is empty")

        total = 0

        # STEP 1: VALIDATE STOCK FIRST
        for item in cart_items:
            product = get_product(item[2])  

            if not product:
                raise HTTPException(status_code=404, detail="Product not found")

            stock = product[4]     
            quantity = item[3]     
            if stock < quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"Insufficient stock for product {item[2]}"
                )

        #  STEP 2: UPDATE STOCK + CALCULATE TOTAL
        for item in cart_items:
            product = get_product(item[2])

            stock = product[4]
            price = product[3]
            quantity = item[3]

            new_stock = stock - quantity

            print("UPDATING:", item[2], "FROM", stock, "TO", new_stock)


            # Update stock in DB
            cursor.execute(
                "UPDATE products SET stock = ? WHERE id = ?",
                (new_stock, item[2])
            )

            cursor.connection.commit()

            total += price * quantity

     

        #  STEP 3: CREATE ORDER
        order_id = create_order(user_id, total)

        #  STEP 4: ADD ORDER ITEMS
        for item in cart_items:
            product = get_product(item[2])
            add_order_item(order_id, item[2], item[3], product[3])

        #  STEP 5: CLEAR CART
        clear_cart(cart[0])
        
        # FINAL COMMIT 
        cursor.connection.commit()


        return {
            "message": "Order placed successfully",
            "order_id": order_id,
            "total": total
        }

    except HTTPException:
        raise
    except Exception as e:
        cursor.connection.rollback()
        raise HTTPException(status_code=500, detail=str(e))


# ===================== ORDER HISTORY =====================
@router.get("/orders/{user_id}")
def get_order_history(user_id: int):
    try:
        # Validation
        if user_id <= 0:
            raise HTTPException(status_code=400, detail="Invalid user ID")

        cursor.execute("SELECT * FROM orders WHERE user_id = ?", (user_id,))
        orders = cursor.fetchall()

        if not orders:
            raise HTTPException(status_code=404, detail="No orders found")

        result = []

        for order in orders:
            order_id = order[0]

            cursor.execute("SELECT * FROM order_items WHERE order_id = ?", (order_id,))
            items = cursor.fetchall()

            result.append({
                "order_id": order_id,
                "total": order[2],
                "created_at": order[3],
                "items": items
            })

        return result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))