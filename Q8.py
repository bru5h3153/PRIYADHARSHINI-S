price=float(input("Enter price :"))
gst=float(input("Enter GST value :"))
gst_amount=(price * gst)/100
final_price=price + gst_amount
print("GST Value",gst_amount)
print("Final price=",final_price)
