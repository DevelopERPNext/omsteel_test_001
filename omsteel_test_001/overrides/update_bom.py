from erpnext.manufacturing.doctype.bom.bom import BOM
import frappe

from frappe.utils import flt, now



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

    # def get_rm_rate(self, args):


    def get_rm_rate(self, args, notify=False, **kwargs):
        """Get raw material rate using moving average from stock ledger"""
        rate = 0
        item_code = args.get("item_code")
        warehouse = args.get("warehouse")
        # warehouse = args.get("warehouse") or self.get_default_warehouse(item_code)

        # frappe.msgprint(f"get_rm_rate Called for Item: {args.get('item_code')}", alert=True)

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


    # # # # ===============  Moving Average ==================
    # # # ========= START  NEW a_a_001 ================================

    def get_moving_average_rate(self, item_code, warehouse=None):
        entries = frappe.db.sql("""
            SELECT
                valuation_rate, posting_date, posting_time,
                voucher_type, voucher_no, actual_qty, stock_value, stock_value_difference, warehouse
            FROM `tabStock Ledger Entry`
            WHERE item_code = %s
              AND is_cancelled = 0
            ORDER BY posting_date DESC, posting_time DESC, creation DESC
            LIMIT 5
        """, (item_code,), as_dict=1)

        if not entries:
            frappe.msgprint(f"❗ لا توجد أي حركة مخزون نهائياً للصنف [{item_code}]", alert=True)
            # return -1
            return 0

        for idx, e in enumerate(entries, 1):
            frappe.msgprint(f"""🔹 السجل {idx} :
            المخزن: {e.warehouse}
            النوع: {e.voucher_type} | المستند: {e.voucher_no}
            التاريخ: {e.posting_date} {e.posting_time} | الكمية: {e.actual_qty}
            التقييم: {e.valuation_rate} | القيمة: {e.stock_value} | الفرق: {e.stock_value_difference}""", alert=True)

            if e.valuation_rate and e.valuation_rate > 0:
                frappe.msgprint(f" سيتم استخدام التقييم {e.valuation_rate} من المخزن [{e.warehouse}]", alert=True)
                return round(e.valuation_rate, 3)

        frappe.msgprint(f" تم العثور على حركات للصنف [{item_code}] لكن كلها بدون تقييم", alert=True)
        return 0


    # # # ===================================================================
    #
    # def get_moving_average_rate(self, item_code, warehouse):
    #     """Get moving average rate with enhanced """
    #
    #     if not frappe.db.exists("Item", item_code):
    #         frappe.msgprint(f"❌ الصنف [{item_code}] غير موجود في النظام", alert=True)
    #         return 0
    #
    #     if not frappe.db.exists("Warehouse", warehouse):
    #         frappe.msgprint(f"❌ المستودع [{warehouse}] غير موجود في النظام", alert=True)
    #         return 0
    #
    #     current_balance = frappe.db.get_value(
    #         "Bin",
    #         {"item_code": item_code, "warehouse": warehouse},
    #         "actual_qty"
    #     ) or 0
    #
    #     if current_balance <= 0:
    #         frappe.msgprint(f"⚠️ الرصيد الحالي للصنف [{item_code}] في [{warehouse}] هو: {current_balance}", alert=True)
    #
    #     entries = frappe.db.sql("""
    #         SELECT
    #             valuation_rate, posting_date, posting_time,
    #             voucher_type, voucher_no, actual_qty, stock_value,
    #             stock_value_difference, stock_uom
    #         FROM `tabStock Ledger Entry`
    #         WHERE item_code = %s
    #           AND warehouse = %s
    #           AND is_cancelled = 0
    #         ORDER BY posting_date DESC, posting_time DESC, creation DESC
    #         LIMIT 10
    #     """, (item_code, warehouse), as_dict=1)
    #
    #     if not entries:
    #         default_rate = frappe.db.get_value("Item", item_code, "valuation_rate") or 0
    #
    #         if default_rate > 0:
    #             frappe.msgprint(f"📌 لا توجد حركات مخزون. سيتم استخدام السعر الافتراضي: {default_rate}", alert=True)
    #             return round(default_rate, 3)
    #         else:
    #             last_purchase_rate = frappe.db.sql("""
    #                 SELECT rate FROM `tabPurchase Invoice Item`
    #                 WHERE item_code = %s
    #                 ORDER BY creation DESC
    #                 LIMIT 1
    #             """, item_code)
    #
    #             if last_purchase_rate:
    #                 rate = last_purchase_rate[0][0]
    #                 frappe.msgprint(f"📌 لا توجد حركات مخزون. سيتم استخدام آخر سعر شراء: {rate}", alert=True)
    #                 return round(rate, 3)
    #             else:
    #                 frappe.msgprint(f"❌ لا توجد أي حركة مخزون أو أسعار متاحة للصنف [{item_code}] في [{warehouse}]",
    #                                 alert=True)
    #                 return 0
    #
    #     frappe.msgprint(f"📊 تم العثور على {len(entries)} حركة مخزون للصنف [{item_code}]", alert=True)
    #
    #     valid_rates = []
    #     for idx, entry in enumerate(entries, 1):
    #         frappe.msgprint(f"""📋 السجل {idx}:
    #         النوع: {entry.voucher_type} | المستند: {entry.voucher_no}
    #         التاريخ: {entry.posting_date} {entry.posting_time}
    #         الكمية: {entry.actual_qty} | التقييم: {entry.valuation_rate}
    #         القيمة: {entry.stock_value} | الفرق: {entry.stock_value_difference}""", alert=True)
    #
    #         if entry.valuation_rate and entry.valuation_rate > 0:
    #             valid_rates.append(entry.valuation_rate)
    #
    #     if valid_rates:
    #         selected_rate = valid_rates[0]
    #         frappe.msgprint(f"✅ سيتم استخدام أحدث سعر تقييم: {selected_rate}", alert=True)
    #         return round(selected_rate, 3)
    #
    #     frappe.msgprint("⚠️ تم العثور على حركات لكن بدون أسعار تقييم صحيحة", alert=True)
    #
    #     fallback_rate = self.get_fallback_rate(item_code)
    #     if fallback_rate > 0:
    #         frappe.msgprint(f"🔄 سيتم استخدام سعر بديل: {fallback_rate}", alert=True)
    #         return round(fallback_rate, 3)
    #
    #     frappe.msgprint("❌ لم يتم العثور على أي سعر صالح للاستخدام", alert=True)
    #     return 0
    #
    # def get_fallback_rate(self, item_code):
    #     """Get fallback rate from various sources"""
    #
    #     item_rate = frappe.db.get_value("Item", item_code, "valuation_rate") or 0
    #     if item_rate > 0:
    #         return item_rate
    #
    #     last_purchase = frappe.db.sql("""
    #         SELECT rate FROM `tabPurchase Invoice Item`
    #         WHERE item_code = %s AND docstatus = 1
    #         ORDER BY creation DESC
    #         LIMIT 1
    #     """, item_code)
    #
    #     if last_purchase:
    #         return last_purchase[0][0]
    #
    #     price_list_rate = frappe.db.get_value(
    #         "Item Price",
    #         {"item_code": item_code, "selling": 0},
    #         "price_list_rate"
    #     ) or 0
    #
    #     return price_list_rate
    #
    # def get_inventory_status_report(self, item_code, warehouse):
    #     """Generate detailed inventory status report"""
    #
    #     item_info = frappe.db.get_value(
    #         "Item",
    #         item_code,
    #         ["item_name", "stock_uom", "valuation_rate", "is_stock_item"]
    #     )
    #
    #     if not item_info:
    #         return f"❌ الصنف [{item_code}] غير موجود"
    #
    #     bin_info = frappe.db.get_value(
    #         "Bin",
    #         {"item_code": item_code, "warehouse": warehouse},
    #         ["actual_qty", "stock_value", "valuation_rate"]
    #     )
    #
    #     last_movements = frappe.db.sql("""
    #         SELECT COUNT(*) as count, MAX(posting_date) as last_date
    #         FROM `tabStock Ledger Entry`
    #         WHERE item_code = %s AND warehouse = %s AND is_cancelled = 0
    #     """, (item_code, warehouse), as_dict=1)
    #
    #     report = f"""
    #     📊 تقرير حالة المخزون:
    #     🏷️ الصنف: {item_info[1]} ({item_code})
    #     📦 الوحدة: {item_info[2]}
    #     🏪 المستودع: {warehouse}
    #
    #     📈 الرصيد الحالي: {bin_info[0] if bin_info else 0}
    #     💰 القيمة: {bin_info[1] if bin_info else 0}
    #     📊 سعر التقييم: {bin_info[2] if bin_info else 0}
    #
    #     📅 آخر حركة: {last_movements[0]['last_date'] if last_movements[0]['last_date'] else 'لا توجد'}
    #     📋 عدد الحركات: {last_movements[0]['count']}
    #     """
    #
    #     return report
    #
    #
    # # ===================================================================

    # # ---------------------------------------------------
    # def get_moving_average_rate(self, item_code, warehouse):
    #     # frappe.msgprint(f"get_moving_average_rate Called for Item: {item_code} in {warehouse}", alert=True)
    #
    #     entries = frappe.db.sql("""
    #         SELECT
    #             valuation_rate, posting_date, posting_time,
    #             voucher_type, voucher_no, actual_qty, stock_value, stock_value_difference
    #         FROM `tabStock Ledger Entry`
    #         WHERE item_code = %s
    #           AND warehouse = %s
    #           AND is_cancelled = 0
    #         ORDER BY posting_date DESC, posting_time DESC, creation DESC
    #         LIMIT 5
    #     """, (item_code, warehouse), as_dict=1)
    #
    #     if not entries:
    #         frappe.msgprint(f"❗ لا توجد أي حركة مخزون للصنف [{item_code}] في [{warehouse}]", alert=True)
    #         return 0
    #
    #     for idx, e in enumerate(entries, 1):
    #         frappe.msgprint(f"""🔹 السجل {idx} :
    #         النوع: {e.voucher_type} | المستند: {e.voucher_no}
    #         التاريخ: {e.posting_date} {e.posting_time} | الكمية: {e.actual_qty}
    #         التقييم: {e.valuation_rate} | القيمة: {e.stock_value} | الفرق: {e.stock_value_difference}""", alert=True)
    #
    #         if e.valuation_rate and e.valuation_rate > 0:
    #             frappe.msgprint(f"✅ سيتم استخدام التقييم {e.valuation_rate}", alert=True)
    #             return round(e.valuation_rate, 3)
    #
    #     frappe.msgprint("❗ تم العثور على حركات لكن بدون Valuation Rate", alert=True)
    #     return 0
    #
    # # ========= END  NEW a_a_001 ================================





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



    # # ========= START  OLD _a_001 ================================
    # # ===============  Moving Average ==================
    # # ===============  Moving Average ==================
    # def get_moving_average_rate(self, item_code, warehouse):
    #     from frappe import get_all
    #     import frappe
    #
    #     entries = get_all(
    #         "Stock Ledger Entry",
    #         filters={
    #             "item_code": item_code,
    #             "warehouse": warehouse,
    #             "is_cancelled": 0
    #         },
    #         fields=[
    #             "posting_date", "posting_time", "actual_qty",
    #             "qty_after_transaction", "stock_value",
    #             "voucher_type", "stock_value_difference", "voucher_no"
    #         ],
    #         order_by="posting_date, posting_time, creation"
    #     )
    #
    #     total_qty = 0.0
    #     total_value = 0.0
    #     current_mar = 0.0
    #
    #     for entry in entries:
    #         if entry.voucher_type == "Stock Reconciliation":
    #             total_qty = entry.qty_after_transaction or 0
    #             total_value = entry.stock_value or 0
    #             current_mar = total_value / total_qty if total_qty > 0 else 0
    #
    #         elif entry.voucher_type == "Stock Entry":
    #             stock_entry_type = frappe.db.get_value("Stock Entry", entry.voucher_no, "stock_entry_type")
    #
    #             if stock_entry_type == "Manufacture":
    #                 manufacture_rate = self.get_manufacture_rate(entry.voucher_no, item_code)
    #                 if manufacture_rate:
    #                     if total_qty + entry.actual_qty > 0:
    #                         total_value = (total_value + (entry.actual_qty * manufacture_rate))
    #                         total_qty += entry.actual_qty
    #                         current_mar = total_value / total_qty
    #                     else:
    #                         current_mar = manufacture_rate
    #                 else:
    #                     total_value += entry.stock_value_difference or 0
    #                     total_qty += entry.actual_qty or 0
    #                     current_mar = total_value / total_qty if total_qty > 0 else 0
    #             else:
    #                 total_value += entry.stock_value_difference or 0
    #                 total_qty += entry.actual_qty or 0
    #                 current_mar = total_value / total_qty if total_qty > 0 else 0
    #
    #         else:
    #             total_value += entry.stock_value_difference or 0
    #             total_qty += entry.actual_qty or 0
    #             current_mar = total_value / total_qty if total_qty > 0 else 0
    #
    #     current_mar = round(current_mar, 3)
    #
    #     frappe.msgprint(f"Final MAR for {item_code}: {current_mar}", alert=True)
    #
    #     return current_mar
    #
    #
    #     # =========================================================================================
    #
    #
    #
    #     # for entry in entries:
    #     #     # frappe.msgprint(
    #     #     #     f"Processing: {entry.voucher_type} {entry.voucher_no} | "
    #     #     #     f"Qty: {entry.actual_qty} | Value Diff: {entry.stock_value_difference}"
    #     #     # )
    #     #
    #     #     if entry.voucher_type == "Stock Reconciliation":
    #     #         total_qty = entry.qty_after_transaction
    #     #         total_value = entry.stock_value
    #     #         current_mar = total_value / total_qty if total_qty else 0
    #     #     else:
    #     #         total_value += entry.stock_value_difference
    #     #         total_qty += entry.actual_qty
    #     #         current_mar = total_value / total_qty if total_qty else 0
    #     #
    #     # current_mar = round(current_mar, 3)
    #     #
    #     # # frappe.msgprint(f"Final Qty: {total_qty}")
    #     # # frappe.msgprint(f"Final Value: {total_value}")
    #     # # frappe.msgprint(f"Correct MAR: {current_mar}")
    #     #
    #     # frappe.msgprint(str(current_mar), alert=True)
    #     #
    #     # return current_mar
    #
    #     # ========= END  OLD _a_001 ================================



    # # ========= START  NEW _a_001 ================================
    #
    # def get_moving_average_rate(self, item_code, warehouse):
    #     entry = frappe.db.sql("""
    #         SELECT valuation_rate
    #         FROM `tabStock Ledger Entry`
    #         WHERE item_code = %s
    #           AND warehouse = %s
    #           AND is_cancelled = 0
    #         ORDER BY posting_date DESC, posting_time DESC, creation DESC
    #         LIMIT 1
    #     """, (item_code, warehouse), as_dict=1)
    #
    #     if entry and entry[0].get("valuation_rate") is not None:
    #         valuation_rate = round(entry[0]["valuation_rate"], 3)
    #         frappe.msgprint(f"Valuation Rate for {item_code}: {valuation_rate}", alert=True)
    #         return valuation_rate
    #     else:
    #         frappe.msgprint(f"No Valuation Rate found for {item_code} in {warehouse}", alert=True)
    #         return 0
    #
    #
    # # # ------------------------------------------------
    # def get_moving_average_rate(self, item_code, warehouse):
    #     entry = frappe.db.sql("""
    #         SELECT valuation_rate
    #         FROM `tabStock Ledger Entry`
    #         WHERE item_code = %s
    #           AND warehouse = %s
    #           AND is_cancelled = 0
    #         ORDER BY posting_date DESC, posting_time DESC, creation DESC
    #         LIMIT 1
    #     """, (item_code, warehouse), as_dict=1)
    #
    #     if entry and entry[0].get("valuation_rate") is not None:
    #         valuation_rate = round(entry[0]["valuation_rate"], 3)
    #         return valuation_rate
    #     else:
    #         return 0
    # # ------------------------------------------------
    #
    # # def get_moving_average_rate(self, item_code, warehouse):
    # #     import frappe
    # #
    # #     entries = frappe.db.sql("""
    # #         SELECT posting_date, posting_time, voucher_type, voucher_no, actual_qty, valuation_rate, stock_value, stock_value_difference
    # #         FROM `tabStock Ledger Entry`
    # #         WHERE item_code = %s
    # #           AND warehouse = %s
    # #           AND is_cancelled = 0
    # #         ORDER BY posting_date DESC, posting_time DESC, creation DESC
    # #         LIMIT 10
    # #     """, (item_code, warehouse), as_dict=1)
    # #
    # #     if not entries:
    # #         frappe.msgprint(f"❗ لا توجد حركة مخزون للصنف [{item_code}] في المخزن [{warehouse}]")
    # #     else:
    # #         for idx, e in enumerate(entries, start=1):
    # #             frappe.msgprint(f"""
    # #             🔹 السجل {idx} :
    # #             النوع: {e.voucher_type} | رقم المستند: {e.voucher_no}
    # #             التاريخ: {e.posting_date} | الكمية: {e.actual_qty}
    # #             Valuation Rate: {e.valuation_rate} | Stock Value: {e.stock_value} | Diff: {e.stock_value_difference}
    # #             """, alert=True)
    #
    # # # ------------------------------------------------
    # def get_moving_average_rate(self, item_code, warehouse):
    #     entry = frappe.db.sql("""
    #         SELECT valuation_rate
    #         FROM `tabStock Ledger Entry`
    #         WHERE item_code = %s
    #           AND warehouse = %s
    #           AND is_cancelled = 0
    #         ORDER BY posting_date DESC, posting_time DESC, creation DESC
    #         LIMIT 1
    #     """, (item_code, warehouse), as_dict=1)
    #
    #     if entry and entry[0].get("valuation_rate") is not None:
    #         valuation_rate = round(entry[0]["valuation_rate"], 3)
    #         frappe.msgprint(f"Valuation Rate for {item_code}: {valuation_rate}", alert=True)
    #         return valuation_rate
    #     else:
    #         frappe.msgprint(f"No Valuation Rate found for {item_code} in {warehouse}", alert=True)
    #         return 0
    # # ------------------------------------------------







    # ------------------------------------------------
    # ------------------------------------------------
    # def get_moving_average_rate(self, item_code, warehouse):
    #     entry = frappe.get_all(
    #         "Stock Ledger Entry",
    #         filters={
    #             "item_code": item_code,
    #             "warehouse": warehouse,
    #             "is_cancelled": 0
    #         },
    #         fields=[
    #             "valuation_rate"
    #         ],
    #         order_by="posting_date desc, posting_time desc, creation desc",
    #         limit=1
    #     )
    #
    #     if entry:
    #         valuation_rate = round(entry[0].valuation_rate or 0, 3)
    #         frappe.msgprint(f"Valuation Rate for {item_code}: {valuation_rate}", alert=True)
    #         return valuation_rate
    #     else:
    #         frappe.msgprint(f"No Stock Ledger Entry found for {item_code} in {warehouse}", alert=True)
    #         return 0


    # ========= END  NEW _a_001 ================================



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

    #     -----------------------------------

    def auto_update_rm_rates(self):
        """"""
        try:
            for item in self.items:
                if not item.bom_no:
                    args = {
                        'item_code': item.item_code,
                        'warehouse': item.source_warehouse,
                        'company': self.company
                    }
                    new_rate = self.get_rm_rate(args)
                    if new_rate and new_rate != item.rate:
                        old_rate = item.rate
                        item.rate = new_rate
                        item.amount = flt(item.qty) * flt(new_rate)
                        frappe.logger().info(f"Updated rate for {item.item_code}: {old_rate} -> {new_rate}")

            self.calculate_cost(save_updates=True)

        except Exception as e:
            frappe.logger().error(f"Error in auto_update_rm_rates for BOM {self.name}: {str(e)}")

    #     -----------------------------------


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


# =============== START Mod a_004 Manufacture Rate from Stock Entry  ==================
# =============== Manufacture Rate from Stock Entry ===============
def get_manufacture_rate(self, voucher_no, item_code):
    """Get rate from Stock Entry (Manufacture) for item"""
    try:
        stock_entry_detail = frappe.get_all(
            "Stock Entry Detail",
            filters={
                "parent": voucher_no,
                "item_code": item_code,
                "s_warehouse": ["is", "not set"]
            },
            fields=["basic_rate", "valuation_rate", "amount", "qty"],
            limit=1
        )

        if stock_entry_detail:
            detail = stock_entry_detail[0]
            if detail.valuation_rate:
                return detail.valuation_rate
            elif detail.amount and detail.qty:
                return detail.amount / detail.qty
            elif detail.basic_rate:
                return detail.basic_rate

        return None
    except Exception as e:
        frappe.log_error(f"Error getting manufacture rate for {voucher_no}: {str(e)}")
        return None


# =============== END Mod a_004 Manufacture Rate from Stock Entry  ==================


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


# ------------------------------------------------------------

def auto_update_bom_costs():
    """"""
    try:
        boms = frappe.get_all(
            "BOM",
            filters={"docstatus": 1, "is_active": 1},
            fields=["name", "modified"]
        )

        updated_count = 0

        for bom_data in boms:
            try:
                bom_doc = frappe.get_doc("BOM", bom_data.name)

                bom_doc.auto_update_rm_rates()

                bom_doc.flags.ignore_validate_update_after_submit = True
                bom_doc.save()

                updated_count += 1
                frappe.logger().info(f"Updated BOM costs for: {bom_data.name}")

            except Exception as e:
                frappe.logger().error(f"Error updating BOM {bom_data.name}: {str(e)}")
                continue

        frappe.db.commit()
        frappe.logger().info(f"Auto update completed for {updated_count}/{len(boms)} BOMs at {now()}")

    except Exception as e:
        frappe.logger().error(f"Error in auto_update_bom_costs: {str(e)}")
        frappe.db.rollback()



# #  ========================================
# #  ========================================
# #  ========================================
# #  ========================================
#  ------------------------------------------


