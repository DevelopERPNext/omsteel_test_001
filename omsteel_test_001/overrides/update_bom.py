from erpnext.manufacturing.doctype.bom.bom import BOM
import frappe
from frappe.utils import flt


class CustomBOM(BOM):
    def calculate_cost(self, save_updates=False, update_hour_rate=False):
        # """Calculate BOM totals"""
        # frappe.db.sql("""
        #     UPDATE `tabBOM`
        #     SET scrap_material_cost = 0, base_scrap_material_cost = 0
        #     WHERE name = %s
        # """, (self.name,))
        #
        # frappe.db.commit()

        self.calculate_op_cost(update_hour_rate)
        self.calculate_rm_cost(save=save_updates)
        self.calculate_sm_cost(save=save_updates)

        if save_updates:
            self.calculate_exploded_cost()

        old_cost = self.total_cost

        # self.total_cost = self.operating_cost + self.raw_material_cost - self.scrap_material_cost
        self.total_cost = self.operating_cost + self.raw_material_cost
        # self.base_total_cost = (
        #     self.base_operating_cost + self.base_raw_material_cost - self.base_scrap_material_cost
        # )
        self.base_total_cost = (
                self.base_operating_cost + self.base_raw_material_cost
        )

        self.scrap_material_cost = 0
        self.base_scrap_material_cost = 0

        if self.total_cost != old_cost:
            self.flags.cost_updated = True





    # # ============= ** { Change Raw Material Cost } ** ===============

    # #  ===============  Mod a_003 26-1-2025 Line ==> (201) ==================
    # ============= ** { Change Raw Material Cost } ** ===============
    # from frappe import throw, get_all, get_cached_value, get_doc

    def get_rm_rate(self, args):
        """Get raw material rate using moving average from stock ledger"""
        rate = 0
        item_code = args.get("item_code")
        warehouse = args.get("warehouse")

        if not warehouse:
            warehouse = self.get_default_warehouse(item_code)
            if not warehouse:
                frappe.throw(f"لم يتم تعيين مستودع افتراضي للصنف {item_code}. يرجى تعيينه في إعدادات الصنف.")

        if args.get("bom_no"):
            rate = frappe.db.get_value("BOM", args.get("bom_no"), "total_cost")
        else:
            rate = self.get_moving_average_rate(item_code, warehouse)

        return rate

    # =============== Item Default default_warehouse ===============
    def get_default_warehouse(self, item_code):
        """ Item Default """
        item_defaults = frappe.get_all(
            "Item Default",
            filters={"parent": item_code},
            fields=["default_warehouse"]
        )

        if item_defaults and item_defaults[0].get("default_warehouse"):
            return item_defaults[0].get("default_warehouse")
        return None

    # # ===============  Moving Average ==================
    # # =============== Moving Average Calculation Based on Stock Ledger ===============
    # def get_moving_average_rate(self, item_code, warehouse):
    #     """Calculate moving average rate based on chronological stock ledger entries"""
    #     from frappe.utils import flt
    #
    #     sle_entries = frappe.get_all(
    #         "Stock Ledger Entry",
    #         filters={"item_code": item_code, "warehouse": warehouse},
    #         fields=["posting_date", "posting_time", "actual_qty", "incoming_rate", "valuation_rate", "stock_value"],
    #         order_by="posting_date, posting_time, creation"
    #     )
    #
    #     balance_qty = 0.0
    #     balance_value = 0.0
    #     moving_average_rate = 0.0
    #
    #     for sle in sle_entries:
    #         if sle.actual_qty > 0:  # Incoming stock (Purchase/Stock Reconciliation)
    #             new_qty = balance_qty + sle.actual_qty
    #             new_value = balance_value + (sle.actual_qty * sle.incoming_rate)
    #
    #             if new_qty > 0:
    #                 moving_average_rate = new_value / new_qty
    #             else:
    #                 moving_average_rate = 0.0
    #
    #             balance_qty = new_qty
    #             balance_value = new_value
    #
    #         else:  # Outgoing stock (Sales/Consumption)
    #             outgoing_qty = abs(sle.actual_qty)
    #             balance_qty -= outgoing_qty
    #             balance_value -= outgoing_qty * moving_average_rate
    #
    #     return moving_average_rate

    # ===============  Moving Average ==================
    # ===============  Moving Average ==================
    def get_moving_average_rate(self, item_code, warehouse):
        from frappe import get_all
        import frappe

        entries = get_all(
            "Stock Ledger Entry",
            filters={
                "item_code": item_code,
                "warehouse": warehouse,
                "is_cancelled": 0
            },
            fields=[
                "posting_date", "posting_time", "actual_qty",
                "qty_after_transaction", "stock_value",
                "voucher_type", "stock_value_difference", "voucher_no"
            ],
            order_by="posting_date, posting_time, creation"
        )

        total_qty = 0.0
        total_value = 0.0
        current_mar = 0.0

        for entry in entries:
            # frappe.msgprint(
            #     f"Processing: {entry.voucher_type} {entry.voucher_no} | "
            #     f"Qty: {entry.actual_qty} | Value Diff: {entry.stock_value_difference}"
            # )

            if entry.voucher_type == "Stock Reconciliation":
                total_qty = entry.qty_after_transaction
                total_value = entry.stock_value
                current_mar = total_value / total_qty if total_qty else 0
            else:
                total_value += entry.stock_value_difference
                total_qty += entry.actual_qty
                current_mar = total_value / total_qty if total_qty else 0

        current_mar = round(current_mar, 3)

        # frappe.msgprint(f"Final Qty: {total_qty}")
        # frappe.msgprint(f"Final Value: {total_value}")
        # frappe.msgprint(f"Correct MAR: {current_mar}")

        frappe.msgprint(str(current_mar), alert=True)

        return current_mar



    #  -------------------------------------------------------------------------------------------
    # def get_rm_rate(self, args):
    #     """Get raw material rate as per valuation rate, last purchase rate, or price list rate"""
    #
    #     rate = 0
    #     item_code = args.get("item_code")
    #
    #
    #     if args.get("bom_no"):
    #         # rate = frappe.db.get_value("BOM", args.get("bom_no"), "total_cost") / args.get("qty")
    #         rate = frappe.db.get_value("BOM", args.get("bom_no"), "total_cost")
    #
    #     else:
    #         """Get Purchase rate as per valuation rate, last purchase rate, or price list rate"""
    #         rate = self.get_average_purchase_rate(item_code)
    #
    #
    #     return rate
    #
    # # # -------------------------
    #
    # def get_average_purchase_rate(self, item_code):
    #     """Fetch the average purchase rate for the given item code."""
    #     purchase_invoices = frappe.get_all(
    #         "Purchase Invoice Item",
    #         filters={"item_code": item_code},
    #         fields=["rate"]
    #     )
    #
    #     if not purchase_invoices:
    #         purchase_invoices = frappe.get_all(
    #             "Purchase Receipt Item",
    #             filters={"item_code": item_code},
    #             fields=["rate"]
    #         )
    #
    #     if purchase_invoices:
    #         total_rate = sum(flt(purchase['rate']) for purchase in purchase_invoices)
    #         average_rate = total_rate / len(purchase_invoices)
    #         return average_rate
    #
    #     return 0
    #
    # # # -------------------------
    #  -------------------------------------------------------------------------------------------


    # # ================================
    # # def get_rm_rate(self, args):
    # #     """Get raw material rate as per valuation rate, last purchase rate, or price list rate"""
    # #
    # #     rate = 0
    # #     if args.get("bom_no"):
    # #         # rate = frappe.db.get_value("BOM", args.get("bom_no"), "total_cost") / args.get("qty")
    # #         rate = frappe.db.get_value("BOM", args.get("bom_no"), "total_cost")
    # #     else:
    # #         pass
    # #
    # #     return rate
    #
    #
    #
    # # #  -----------------------------------
    #
    # # #  -----------------------------------
    #
    #
    # # def get_rm_rate(self, args):
    # #     rate = 0
    # #     stock_qty_scrap = 0
    # #
    # #     bom_no = args.get("bom_no")
    # #     item_code = args.get("item_code")
    # #     selected_item_code = item_code
    # #
    # #     # if bom_no:
    # #     if bom_no and item_code:
    # #         bom_items = frappe.get_all(
    # #             "BOM Item",
    # #             filters={"parent": bom_no},
    # #             fields=["item_code" , "qty"]
    # #         )
    # #         bom_item_codes = [item.get('item_code') for item in bom_items]
    # #
    # #
    # #         """Fetch the finished item and quantity from the BOM document."""
    # #
    # #         bom_doc = frappe.get_doc("BOM", bom_no)
    # #
    # #         finished_item_code = bom_doc.item
    # #         finished_item_qty = bom_doc.quantity
    # #
    # #         frappe.msgprint(str("============"))
    # #         frappe.msgprint(f"Finished Item Code: {finished_item_code}")
    # #         frappe.msgprint(f"Finished Item Quantity: {finished_item_qty}")
    # #         frappe.msgprint(str("============"))
    # #
    # #         # Check if the finished item code matches the selected item code
    # #         if finished_item_code == selected_item_code:
    # #             frappe.msgprint(f"Selected Item Code matches with BOM item code: {finished_item_code}")
    # #             frappe.msgprint(f"Finished Item Quantity: {finished_item_qty}")
    # #
    # #             scrap_items_all = frappe.get_all(
    # #                 "BOM Scrap Item",
    # #                 filters={"parent": args.get("bom_no"), "item_code": item_code},
    # #                 fields=["stock_qty"]
    # #             )
    # #
    # #             stock_qty_scrap = sum([flt(scrap.get('stock_qty', 0)) for scrap in scrap_items_all])
    # #
    # #             # total_qty_bom =  finished_item_qty + stock_qty_scrap
    # #
    # #             frappe.msgprint(f"Scrap items fetched: {scrap_items_all}")
    # #             frappe.msgprint(str(bom_items))
    # #             frappe.msgprint(str("-------------"))
    # #             # frappe.msgprint(str(finish_item))
    # #             frappe.msgprint(str("-------------"))
    # #             frappe.msgprint(str(bom_item_codes))
    # #             frappe.msgprint(str("-------------"))
    # #
    # #
    # #             total_cost = frappe.db.get_value("BOM", bom_no, "total_cost")
    # #             # qty = args.get("qty", 1)
    # #             total_qty = finished_item_qty + stock_qty_scrap
    # #
    # #             if total_qty > 0:
    # #                 # rate = total_cost / total_qty
    # #                 rate = total_cost * total_qty
    # #
    # #             frappe.msgprint(str("-------------"))
    # #             frappe.msgprint(str(total_cost))
    # #             frappe.msgprint(str(stock_qty_scrap))
    # #             frappe.msgprint(str(finished_item_qty))
    # #             frappe.msgprint(str(total_qty))
    # #             frappe.msgprint(str("-------------"))
    # #             frappe.msgprint(str(rate))
    # #
    # #
    # #         else:
    # #             """Get Purchase rate as per valuation rate, last purchase rate, or price list rate"""
    # #
    # #             rate = self.get_average_purchase_rate(item_code)
    # #
    # #     return rate
    # #
    # # def get_average_purchase_rate(self, item_code):
    # #     """Fetch the last purchase rate for the given item code."""
    # #     last_purchase = frappe.get_all(
    # #         "Purchase Invoice Item",
    # #         filters={"item_code": item_code},
    # #         fields=["rate"],
    # #         order_by="creation desc",
    # #         limit=1
    # #     )
    # #
    # #     if not last_purchase:
    # #         last_purchase = frappe.get_all(
    # #             "Purchase Receipt Item",
    # #             filters={"item_code": item_code},
    # #             fields=["rate"],
    # #             order_by="creation desc",
    # #             limit=1
    # #         )
    # #
    # #     if last_purchase:
    # #         return flt(last_purchase[0].rate)
    # #
    # #     return 0
    # # ================================



    # #  -----------------------------------
    # #  -----------------------------------
    # #  -----------------------------------

    # # # ============= ** { Change Raw Material Cost } ** ===============
    #
    # def get_rm_rate(self, args):
    #     """Get raw material rate as per valuation rate, last purchase rate, or price list rate"""
    #
    #     rate = 0
    #     bom_no = args.get("bom_no")
    #     item_code = args.get("item_code")
    #
    #     if bom_no and item_code:
    #         bom_items = frappe.get_all(
    #             "BOM Item",
    #             filters={"parent": bom_no},
    #             fields=["item_code", "qty"]
    #         )
    #         bom_item_codes = [item.get('item_code') for item in bom_items]
    #
    #         bom_doc = frappe.get_doc("BOM", bom_no)
    #         finished_item_code = bom_doc.item
    #         finished_item_qty = bom_doc.quantity
    #
    #         # frappe.msgprint("============")
    #         # frappe.msgprint(f"Finished Item Code: {finished_item_code}")
    #         # frappe.msgprint(f"Finished Item Quantity: {finished_item_qty}")
    #         # frappe.msgprint("============")
    #
    #         if finished_item_code == item_code:
    #             # frappe.msgprint(f"Selected Item Code matches with BOM item code: {finished_item_code}")
    #             # frappe.msgprint(f"Finished Item Quantity: {finished_item_qty}")
    #
    #             scrap_items_all = frappe.get_all(
    #                 "BOM Scrap Item",
    #                 filters={"parent": bom_no, "item_code": item_code},
    #                 fields=["stock_qty"]
    #             )
    #
    #             stock_qty_scrap = sum([flt(scrap.get('stock_qty', 0)) for scrap in scrap_items_all])
    #
    #             total_cost = frappe.db.get_value("BOM", bom_no, "total_cost")
    #             total_qty = finished_item_qty + stock_qty_scrap
    #
    #             if total_qty > 0:
    #                 # rate = total_cost / total_qty
    #                 rate = total_cost * total_qty
    #             else:
    #                 rate = 0
    #
    #             # frappe.msgprint("-------------")
    #             # frappe.msgprint(str(total_cost))
    #             # frappe.msgprint(str(stock_qty_scrap))
    #             # frappe.msgprint(str(finished_item_qty))
    #             # frappe.msgprint(str(total_qty))
    #             # frappe.msgprint("-------------")
    #             # frappe.msgprint(str(rate))
    #         else:
    #             rate = self.get_average_purchase_rate(item_code)
    #     else:
    #         """Get Purchase rate as per valuation rate, last purchase rate, or price list rate"""
    #         rate = self.get_average_purchase_rate(item_code)
    #
    #     return rate
    #
    # # -------------------------
    #
    # def get_average_purchase_rate(self, item_code):
    #     """Fetch the average purchase rate for the given item code."""
    #     purchase_invoices = frappe.get_all(
    #         "Purchase Invoice Item",
    #         filters={"item_code": item_code},
    #         fields=["rate"]
    #     )
    #
    #     if not purchase_invoices:
    #         purchase_invoices = frappe.get_all(
    #             "Purchase Receipt Item",
    #             filters={"item_code": item_code},
    #             fields=["rate"]
    #         )
    #
    #     if purchase_invoices:
    #         total_rate = sum(flt(purchase['rate']) for purchase in purchase_invoices)
    #         average_rate = total_rate / len(purchase_invoices)
    #         return average_rate
    #
    #     return 0
    #
    # # -------------------------



# frappe.msgprint("test  ---- 2", alert=True)
# frappe.msgprint(str(total_qty), alert=True)
# frappe.msgprint(str(total_value), alert=True)
# frappe.msgprint(str(mar), alert=True)



# frappe.msgprint(f"Final Qty: {total_qty}", alert=True)
# frappe.msgprint(f"Final Value: {total_value}", alert=True)
# frappe.msgprint(f"Calculated MAR: {current_mar}", alert=True)
#
# frappe.msgprint(f"Final Qty: {total_qty} Final Value: {total_value} Calculated MAR: {current_mar}")


# =============== Mod a_003 get_stock_reconciliation_for_opening_stock ==================
# =============== Helper Function for Opening Stock ===============
def get_stock_reconciliation_for_opening_stock(item_code, warehouse):
    """Get initial opening stock balance for moving average calculation"""
    opening_stock = frappe.get_all(
        "Stock Ledger Entry",
        filters={
            "item_code": item_code,
            "warehouse": warehouse,
            "voucher_type": "Stock Reconciliation",
            "is_cancelled": 0
        },
        fields=["actual_qty", "valuation_rate", "stock_value"],
        order_by="posting_date, posting_time",
        limit=1
    )

    if opening_stock:
        return {
            "qty": opening_stock[0].actual_qty,
            "rate": opening_stock[0].valuation_rate,
            "value": opening_stock[0].stock_value
        }
    return None






# # =============== Mod a_002 get_stock_reconciliation_for_opening_stock ==================
# def get_stock_reconciliation_for_opening_stock(item_code):
#     """ """
#     stock_recon_items = frappe.get_all(
#         "Stock Reconciliation Item",
#         filters={"item_code": item_code},
#         fields=["parent", "valuation_rate", "qty"]
#     )
#
#     opening_recons = []
#     for item in stock_recon_items:
#         recon_doc = frappe.get_doc("Stock Reconciliation", item["parent"])
#         if recon_doc.docstatus == 1 and recon_doc.purpose == "Opening Stock":
#             opening_recons.append({
#                 "valuation_rate": item["valuation_rate"],
#                 "qty": item["qty"]
#             })
#
#     return opening_recons
#
# #  ========================================
# #  ========================================
# #  ========================================
# #  ========================================
#  ------------------------------------------



