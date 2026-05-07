# Copyright (c) 2024, Mahmoud Khattab
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe import _

import json
from frappe.utils import flt


from frappe.utils import nowdate, now_datetime

import uuid

# import re


from erpnext.stock.doctype.stock_entry.stock_entry import StockEntry


from erpnext.stock.doctype.batch.batch import get_batch_qty




@frappe.whitelist()
def create_print_msg(doc, method=None):
    frappe.msgprint(str("Production Items has been created."), alert=True)
    doc.reload()



# # Server Script
#
# if "validate" in doc.description:
# 	frappe.msgprint("Before Save ")
#
# if "validate" in doc.description:
# 	frappe.msgprint("Before Save ", alert=True)
#
# if doc.get("item_code"):
#     frappe.msgprint("The item_code exists.",


# ========================================================================
# ========================================================================
# ========= Updates rate and availability of all the items for a given Stock Entry ========







@frappe.whitelist()
def get_stock_and_rate(doc_name):
    """
    Updates rate and availability of all the items for a given Stock Entry.
    Called from Update Rate and Availability button.
    """

    if isinstance(doc_name, str):
        doc = frappe.get_doc("Stock Entry", doc_name)

    # ======== START IF Condition Check  =============
    update_rate_check_detail = frappe.get_all(
        "Stock Entry",
        filters={"name": doc.name},
        fields=["update_rate", ],
    )
    update_rate_check_info = update_rate_check_detail[0].get('update_rate')

    doc = frappe.get_doc("Stock Entry", doc_name)
    doc.set_work_order_details()
    doc.set_transfer_qty()
    doc.set_actual_qty()
    doc.calculate_rate_and_amount()
    doc.save()

    bom_no = doc.bom_no
    bom_item_detail = frappe.get_all(
        "BOM Item",
        filters={"parent": bom_no, },
        fields=["item_code", "rate"],
    )

    bom_item_item_code = bom_item_detail[0].get('item_code')
    bom_item_rate = bom_item_detail[0].get('rate')

    frappe.db.sql("""
                UPDATE `tabStock Entry Detail`
                SET basic_rate = %s, valuation_rate = %s
                WHERE parent = %s AND item_code = %s
            """, (bom_item_rate, bom_item_rate, doc_name, bom_item_item_code))

    frappe.db.commit()

    # frappe.throw(str(bom_item_detail))

    # # ============= ** { Change Raw Material Cost } ** ===============
    #
    # # Execute the SQL update
    # frappe.db.sql("""
    #     UPDATE `tabStock Entry Detail`
    #     SET
    #         basic_rate = %s,
    #         valuation_rate = %s,
    #         basic_amount = qty * %s,
    #         amount = qty * %s
    #     WHERE parent = %s AND item_code = %s
    # """, (
    #     flt(bom_item_rate), flt(bom_item_rate), flt(bom_item_rate), flt(bom_item_rate), doc_name,
    #     bom_item_item_code))
    #
    # frappe.db.commit()
    #
    # frappe.msgprint(" ** Valuation Rate updated successfully!", alert=True)

    # # ============= ** { Change Raw Material Cost } ** ===============


    #
    # # if update_rate_check_info == 1 or update_rate_check_info == 0:
    frappe.db.set_value("Stock Entry", doc.name, "update_rate", 1)

    return "Stock and rate updated successfully"






# ========================================================================
# ========================================================================
# ========= Updates rate and availability of Is Finished Item for a given Stock Entry ========




#  ===============  Mod a_001 26-1-2025 Line ==> (132) ==================


@frappe.whitelist()
def get_stock_and_rate_standard_valuation_rate(doc_name):
    """
    Updates basic_rate and valuation_rate for all items in a given Stock Entry where is_finished_item is 1.
    Called from Update Rate and Availability button.
    """

    pass


    # if isinstance(doc_name, str):
    #     doc = frappe.get_doc("Stock Entry", doc_name)
    #
    #     stock_entry_items = frappe.get_all(
    #         "Stock Entry Detail",
    #         filters={"parent": doc_name, "is_finished_item": 1},
    #         fields=["name", "basic_rate", "standard_valuation_rate", "valuation_rate", "basic_amount", "qty", "amount"]
    #     )
    #
    #     # if not stock_entry_items:
    #     #     # # frappe.msgprint(_("No finished items found to update rate."), alert=True)
    #     #     return
    #
    #     if stock_entry_items:
    #         # new_basic_rate_2 = stock_entry_items[0].get("basic_rate")
    #
    #         # for item in stock_entry_items:
    #         #     query = """
    #         #         UPDATE `tabStock Entry Detail`
    #         #         SET standard_valuation_rate = %s
    #         #         WHERE name = %s
    #         #     """
    #         #     params = (new_basic_rate_2, item.get("name"))
    #         #     frappe.db.sql(query, params)
    #         #
    #         # frappe.db.commit()
    #
    #         # =================================
    #         for item in stock_entry_items:
    #             new_basic_amount = flt(item.get("valuation_rate") * item.get("qty"))
    #
    #             frappe.db.sql("""
    #                                         UPDATE `tabStock Entry Detail`
    #                                         SET basic_rate = %s, basic_amount = %s, amount = %s
    #                                         WHERE name = %s
    #                                     """,
    #                           (item.get("valuation_rate"), new_basic_amount, new_basic_amount, item.get("name")))
    #
    #         frappe.db.commit()
    #
    #     # =========   Raw Materials  ===================
    #     stock_entry_items_raw_materials = frappe.get_all(
    #         "Stock Entry Detail",
    #         filters={"parent": doc_name, "is_finished_item": 0, "is_scrap_item": 0},
    #         fields=["name", "basic_rate", "standard_valuation_rate", "valuation_rate", "basic_amount", "qty", "amount"]
    #     )
    #
    #     if stock_entry_items_raw_materials:
    #         for item_rm in stock_entry_items_raw_materials:
    #             new_basic_amount_rm = flt(item_rm.get("valuation_rate") * item_rm.get("qty"))
    #
    #             frappe.db.sql("""
    #                                                 UPDATE `tabStock Entry Detail`
    #                                                 SET basic_rate = %s, basic_amount = %s, amount = %s
    #                                                 WHERE name = %s
    #                                             """,
    #                           (item_rm.get("valuation_rate"), new_basic_amount_rm, new_basic_amount_rm, item_rm.get("name")))
    #
    #         frappe.db.commit()
    #
    #     # else:
    #     #     pass
    #
    #     # =========   ReCalc. Total Value Difference (Incoming - Outgoing)  ===================
    #     # Calculate total_incoming_value (Finished Items + Scrap Items)
    #     total_incoming = frappe.db.sql("""
    #                     SELECT SUM(basic_amount)
    #                     FROM `tabStock Entry Detail`
    #                     WHERE
    #                         parent = %s
    #                         AND (is_finished_item = 1 OR is_scrap_item = 1)
    #                 """, doc_name)[0][0] or 0
    #
    #     # Calculate total_outgoing_value (Raw Materials)
    #     total_outgoing = frappe.db.sql("""
    #                     SELECT SUM(basic_amount)
    #                     FROM `tabStock Entry Detail`
    #                     WHERE
    #                         parent = %s
    #                         AND is_finished_item = 0
    #                         AND is_scrap_item = 0
    #                 """, doc_name)[0][0] or 0
    #
    #     # Update Stock Entry fields
    #     frappe.db.set_value("Stock Entry", doc_name, {
    #         "total_incoming_value": flt(total_incoming, 4),
    #         "total_outgoing_value": flt(total_outgoing, 4),
    #         "value_difference": flt(total_incoming - total_outgoing, 4)
    #     })
    #
    #     frappe.db.commit()
    #
    #     return {
    #         "total_incoming_value": flt(total_incoming, 4),
    #         "total_outgoing_value": flt(total_outgoing, 4),
    #         "value_difference": flt(total_incoming - total_outgoing, 4)
    #     }
    #
    # else:
    #     pass
    #     # frappe.msgprint(_("Invalid document name."), alert=True)




# =========   ReCalc. Total Value Difference (Incoming - Outgoing)  Method ===================
@frappe.whitelist()
def recalc_total_incoming_value(doc_name):
    if isinstance(doc_name, str):
        try:
            # =========   ReCalc. Total Value Difference (Incoming - Outgoing)  ===================
            # Calculate total_incoming_value (Finished Items + Scrap Items)
            total_incoming = frappe.db.sql("""
                SELECT SUM(basic_amount) 
                FROM `tabStock Entry Detail` 
                WHERE 
                    parent = %s 
                    AND (is_finished_item = 1 OR is_scrap_item = 1)
            """, doc_name)[0][0] or 0

            # Calculate total_outgoing_value (Raw Materials)
            total_outgoing = frappe.db.sql("""
                SELECT SUM(basic_amount) 
                FROM `tabStock Entry Detail` 
                WHERE 
                    parent = %s 
                    AND is_finished_item = 0 
                    AND is_scrap_item = 0
            """, doc_name)[0][0] or 0

            # Update Stock Entry fields
            frappe.db.set_value("Stock Entry", doc_name, {
                "total_incoming_value": flt(total_incoming, 4),
                "total_outgoing_value": flt(total_outgoing, 4),
                "value_difference": flt(total_incoming - total_outgoing, 4)
            })

            frappe.db.commit()

            return {
                "total_incoming_value": flt(total_incoming, 4),
                "total_outgoing_value": flt(total_outgoing, 4),
                "value_difference": flt(total_incoming - total_outgoing, 4)
            }

        except Exception as e:
            frappe.log_error(frappe.get_traceback(), "Recalc Total Incoming Value Error")
            frappe.throw(f"An error occurred: {str(e)}")
    else:
        frappe.throw("Invalid document name.")








#  ===============  Mod a_002 26-1-2025 Line ==> (300) ======



@frappe.whitelist()
def get_stock_and_rate_standard_valuation_rate_mtfm(doc_name):
    """
    Updates basic_rate and valuation_rate for all items in a given Stock Entry where is_finished_item is 0.
    Called from Update Rate and Availability button.
    Material Transfer for Manufacture
    """

    if isinstance(doc_name, str):
        doc = frappe.get_doc("Stock Entry", doc_name)

        # =========   ReCalc. Total Value Difference (Incoming - Outgoing)  ===================
        # Calculate total_incoming_value (Finished Items + Scrap Items)
        total_incoming = frappe.db.sql("""
                        SELECT SUM(basic_amount) 
                        FROM `tabStock Entry Detail` 
                        WHERE 
                            parent = %s 
                            AND (is_finished_item = 0 AND is_scrap_item = 0)
                    """, doc_name)[0][0] or 0

        # Calculate total_outgoing_value (Raw Materials)
        total_outgoing = frappe.db.sql("""
                        SELECT SUM(basic_amount) 
                        FROM `tabStock Entry Detail` 
                        WHERE 
                            parent = %s 
                            AND is_finished_item = 0 
                            AND is_scrap_item = 0
                    """, doc_name)[0][0] or 0

        # Update Stock Entry fields
        frappe.db.set_value("Stock Entry", doc_name, {
            "total_incoming_value": flt(total_incoming, 4),
            "total_outgoing_value": flt(total_outgoing, 4),
            "value_difference": flt(total_incoming - total_outgoing, 4)
        })

        frappe.db.commit()

        return {
            "total_incoming_value": flt(total_incoming, 4),
            "total_outgoing_value": flt(total_outgoing, 4),
            "value_difference": flt(total_incoming - total_outgoing, 4)
        }

    else:
        pass
        # frappe.msgprint(_("Invalid document name."), alert=True)




#  ===================================================



#
# @frappe.whitelist()
# def get_stock_and_rate_standard_valuation_rate(doc_name):
#     """
#     Updates basic_rate and valuation_rate for all items in a given Stock Entry where is_finished_item is 1.
#     Called from Update Rate and Availability button.
#     """
#
#     if isinstance(doc_name, str):
#         doc = frappe.get_doc("Stock Entry", doc_name)
#
#         stock_entry_items = frappe.get_all(
#             "Stock Entry Detail",
#             filters={"parent": doc_name, "is_finished_item": 1},
#             fields=["name", "basic_rate", "standard_valuation_rate"]
#         )
#
#         # if not stock_entry_items:
#         #     # # frappe.msgprint(_("No finished items found to update rate."), alert=True)
#         #     return
#
#         if stock_entry_items:
#             new_basic_rate_2 = stock_entry_items[0].get("basic_rate")
#
#             for item in stock_entry_items:
#                 query = """
#                     UPDATE `tabStock Entry Detail`
#                     SET standard_valuation_rate = %s
#                     WHERE name = %s
#                 """
#                 params = (new_basic_rate_2, item.get("name"))
#                 frappe.db.sql(query, params)
#
#             frappe.db.commit()
#         else:
#             pass
#     else:
#         pass
#         # frappe.msgprint(_("Invalid document name."), alert=True)







@frappe.whitelist()
def get_stock_and_rate_is_finished_item(doc_name):
    """
    Updates basic_rate and valuation_rate for all items in a given Stock Entry where is_finished_item is 1.
    Called from Update Rate and Availability button.
    """

    if isinstance(doc_name, str):
        doc = frappe.get_doc("Stock Entry", doc_name)

        stock_entry_items = frappe.get_all(
            "Stock Entry Detail",
            filters={"parent": doc_name, "is_finished_item": 1},
            fields=["name", "basic_rate", "standard_valuation_rate"]
        )

        if not stock_entry_items:
            frappe.msgprint(_("No finished items found to update rate."), alert=True)
            return

        new_basic_rate = stock_entry_items[0].get("standard_valuation_rate")

        for item in stock_entry_items:
            query = """
                UPDATE `tabStock Entry Detail`
                SET basic_rate = %s, valuation_rate = %s
                WHERE name = %s
            """
            params = (new_basic_rate, new_basic_rate, item.get("name"))
            frappe.db.sql(query, params)


        frappe.db.commit()

    else:
        frappe.msgprint(_("Invalid document name."), alert=True)














# ----------------------------
# @frappe.whitelist()
# def get_stock_and_rate_is_finished_item(doc_name):
#     """
#     Updates basic_rate and valuation_rate for all items in a given Stock Entry where is_finished_item is 1.
#     Called from Update Rate and Availability button.
#     """
#
#     if isinstance(doc_name, str):
#         doc = frappe.get_doc("Stock Entry", doc_name)
#
#         stock_entry_items = frappe.get_all(
#             "Stock Entry Detail",
#             filters={"parent": doc_name, "is_finished_item": 1},
#             fields=["name", "basic_rate", "standard_valuation_rate"]
#         )
#
#         if not stock_entry_items:
#             frappe.msgprint(_("No finished items found to update rate."), alert=True)
#             return
#
#         new_basic_rate_2 = stock_entry_items[0].get("basic_rate")
#
#         for item in stock_entry_items:
#             query = """
#                 UPDATE `tabStock Entry Detail`
#                 SET standard_valuation_rate = %s
#                 WHERE name = %s
#             """
#             params = (new_basic_rate_2, item.get("name"))
#             frappe.db.sql(query, params)
#
#         new_basic_rate = stock_entry_items[0].get("standard_valuation_rate")
#
#         for item in stock_entry_items:
#             query = """
#                 UPDATE `tabStock Entry Detail`
#                 SET basic_rate = %s, valuation_rate = %s
#                 WHERE name = %s
#             """
#             params = (new_basic_rate, new_basic_rate, item.get("name"))
#             frappe.db.sql(query, params)
#
#         frappe.db.commit()
#
#     else:
#         frappe.msgprint(_("Invalid document name."), alert=True)
#












# ========================================================================
# ========================================================================


# -----------------------------------------------------------------

#  ************ ===============  ****************

@frappe.whitelist(allow_guest=True)
def update_stock_entry_items(doc, method=None):
    """
    Updates the items table of a Stock Entry based on BOM data.

    Args:
        doc (Document): The Stock Entry document.
    """

    if isinstance(doc, str):
        doc = frappe.get_doc("Stock Entry", doc)

    # Check if the Stock Entry type is 'Manufacture'
    if doc.stock_entry_type != "Manufacture":
        # frappe.msgprint("This script only works for 'Manufacture' type Stock Entries.", alert=True)
        return

    # ======== START IF Condition Check  =============
    # if doc.bom_check == 1:

    bom_check_detail = frappe.get_all(
        "Stock Entry",
        filters={"name": doc.name},
        fields=["bom_check",],
    )
    bom_check_info = bom_check_detail[0].get('bom_check')


    bom_no = doc.bom_no
    bom_production_item_check_detail = frappe.get_all(
        "BOM",
        filters={"name": bom_no},
        fields=["item", "quantity", "standard_deviation_a_001"],
    )

    bom_production_item_check_info = bom_production_item_check_detail[0].get('quantity')
    bom_production_item_code = bom_production_item_check_detail[0].get('item')
    bom_production_standard_deviation_a_001 = bom_production_item_check_detail[0].get('standard_deviation_a_001')
    # frappe.msgprint(f"Item Code: {bom_production_item_code} , Qty {bom_production_item_check_info}")

    # ======== START Fetch total_cost From BOM  =============

    bom_fetch_total_cost = frappe.get_all(
        "BOM",
        filters={"name": bom_no,},
        fields=["total_cost"]
    )

    if not bom_fetch_total_cost:
        frappe.throw(_("BOM Total Cost not found."))

    bom_total_cost = bom_fetch_total_cost[0].get('total_cost')


    # frappe.msgprint(str(bom_fetch_total_cost))
    # frappe.msgprint(str("--------------"))
    # frappe.msgprint(str(bom_total_cost))



    # ======== END Fetch total_cost From BOM  ===============


    stock_entry_detail_check_details = frappe.get_all(
        "Stock Entry Detail",
        filters={"parent": doc.name},
        fields=["item_code", "qty"],
    )

    for stock_entry_detail_check_detail in stock_entry_detail_check_details:
        stock_entry_item_code = stock_entry_detail_check_detail.get('item_code')
        stock_entry_item_qty = stock_entry_detail_check_detail.get('qty')

        # frappe.msgprint(f"Item Code: {stock_entry_item_code} , Qty {stock_entry_item_qty}")

        if stock_entry_item_code == bom_production_item_code:
            calc_a_test = (bom_production_item_check_info / stock_entry_item_qty)

    # # Check if a result is returned and extract the value
    # if bom_check_info == 0:
    if bom_check_info == 1 or bom_check_info == 0:
    # if bom_check_info == 1:
        # Get the BOM No from the Stock Entry
        bom_no = doc.bom_no
        if not bom_no:
            frappe.msgprint("BOM No is missing in the Stock Entry.", alert=True)
            return

        # Get the items from the Stock Entry
        stock_entry_items = frappe.get_all(
            "Stock Entry Detail",
            filters={"parent": doc.name},
            fields=["item_code", "qty", "basic_rate"]
        )

        # BOM document
        bom_scrap_items = frappe.get_all(
            "BOM Scrap Item",
            filters={"parent": bom_no},
            fields=["parent", "parentfield", "item_code", "item_name", "rate", "stock_qty", "stock_uom" , "standard_deviation_a_010"]
        )

        # Create dictionaries to map item_code to qty in BOM Scrap Items and Stock Entry
        bom_scrap_dict = {item["item_code"]: item for item in bom_scrap_items}
        stock_entry_dict = {item["item_code"]: item for item in stock_entry_items}

        # frappe.msgprint(str(bom_scrap_dict))
        # frappe.msgprint(str(stock_entry_dict))

        # Retrieve Stock of the Work Order document
        bom_scrap_items_work_order = frappe.get_all(
            "Work Order",
            filters={"name": doc.work_order},
            fields=["scrap_warehouse"]
        )

        # Check if we got a result and extract the value
        if bom_scrap_items:
            scrap_warehouse_value = bom_scrap_items_work_order[0].get('scrap_warehouse')
        # ------------------------------

        # ==================== START ======================
        # Retrieve Qty To Manufacture From Work Order document
        qty_to_manufacture_work_order = frappe.get_all(
            "Work Order",
            filters={"name": doc.work_order},
            fields=["qty", "material_transferred_for_manufacturing", "produced_qty", "process_loss_qty"]
        )

        qty_to_manufacture_work_order_data = qty_to_manufacture_work_order[0].get('qty')
        qty_to_material_transferred_for_manufacturing = qty_to_manufacture_work_order[0].get('material_transferred_for_manufacturing')
        qty_to_produced_qty= qty_to_manufacture_work_order[0].get('produced_qty')
        qty_to_process_loss_qty = qty_to_manufacture_work_order[0].get('process_loss_qty')

        # # frappe.msgprint(str(qty_to_manufacture_work_order_data), alert=True)
        # frappe.msgprint(str(qty_to_manufacture_work_order_data))

        # ==================== END ======================

        # ==================== START ======================

        # Get the items (Is Finished Item) Stock Entry
        is_finished_item = frappe.get_all(
            "Stock Entry Detail",
            filters={
                "parent": doc.name,
                "is_finished_item": 1
            },
            fields=["item_code", "qty", "basic_rate", "is_finished_item", "standard_deviation_a_020"]
        )

        is_finished_item_item = is_finished_item[0].get('item_code')
        is_finished_item_item_qty = is_finished_item[0].get('qty')
        is_finished_item_item_is_finished_item = is_finished_item[0].get('is_finished_item')

        # frappe.msgprint(str(is_finished_item_item))
        # frappe.msgprint(str(is_finished_item_item_qty))
        # frappe.msgprint(str(is_finished_item_item_is_finished_item))
        # frappe.msgprint(str("=================="))

        # Retrieve (Is Finished Item) From Work Order document
        is_finished_item_work_order = frappe.get_all(
            "BOM",
            filters={"name": doc.bom_no},
            fields=["item", "item_name", "quantity"]
        )

        is_finished_item_work_order_item = is_finished_item_work_order[0].get('item')
        is_finished_item_work_order_item_name = is_finished_item_work_order[0].get('item_name')
        is_finished_item_work_order_item_qty = is_finished_item_work_order[0].get('quantity')

        # frappe.msgprint(str(is_finished_item_work_order_item))
        # frappe.msgprint(str(is_finished_item_work_order_item_name))
        # frappe.msgprint(str(is_finished_item_work_order_item_qty))

        # # # Calculate Qty To Manufacture
        # # calc_qty_to_manufacture = is_finished_item_work_order_item_qty * qty_to_manufacture_work_order_data
        #
        # # ============ Quantity Separated ==============
        # # Calculate Qty To Manufacture
        # if qty_to_material_transferred_for_manufacturing != 0:
        #     calc_qty_to_manufacture = is_finished_item_work_order_item_qty * qty_to_material_transferred_for_manufacturing
        # else:
        #     calc_qty_to_manufacture = is_finished_item_work_order_item_qty * qty_to_manufacture_work_order_data


        # # ============ Quantity Calculation ==============
        # total_qty = qty_to_manufacture_work_order_data + qty_to_material_transferred_for_manufacturing

        # Step 2: Calculate the sum of 'qty_to_produced_qty' and 'qty_to_process_loss_qty'
        total_produced_and_loss_qty = qty_to_produced_qty + qty_to_process_loss_qty

        # Step 3: Subtract the sum of 'qty_to_produced_qty' and 'qty_to_process_loss_qty' from 'qty_to_material_transferred_for_manufacturing'
        remaining_material_qty = qty_to_material_transferred_for_manufacturing - total_produced_and_loss_qty

        # Step 4: Calculate Qty To Manufacture
        # ============ Quantity Separated ==============
        # Step 4: Calculate Qty To Manufacture using the remaining material quantity if it's not zero
        if remaining_material_qty > 0:
            if qty_to_material_transferred_for_manufacturing != 0:
                calc_qty_to_manufacture = is_finished_item_work_order_item_qty * remaining_material_qty
            else:
                calc_qty_to_manufacture = is_finished_item_work_order_item_qty * qty_to_manufacture_work_order_data
        else:
            calc_qty_to_manufacture = is_finished_item_work_order_item_qty * qty_to_manufacture_work_order_data

        # Update the quantity in the "Stock Entry Detail" table
        frappe.db.set_value(
            "Stock Entry Detail",
            {"parent": doc.name,
             "is_finished_item": 1},
            {
                "qty": calc_qty_to_manufacture,
                "standard_deviation_a_020": bom_production_standard_deviation_a_001,
                "basic_rate": bom_total_cost,
                "valuation_rate": bom_total_cost,
                "basic_amount": bom_total_cost * calc_qty_to_manufacture,
                "amount": bom_total_cost * calc_qty_to_manufacture
            }
        )

        # ==================== END ======================

        # Compare bom_scrap_dict and stock_entry_dict for differences
        for item_code, bom_item in bom_scrap_dict.items():
            bom_qty = bom_item["stock_qty"]
            bom_rate = bom_item["rate"]
            stock_entry_item = stock_entry_dict.get(item_code)

            if stock_entry_item:
                stock_entry_qty = stock_entry_item["qty"]

                # ======== Change ==============
                # if stock_entry_qty != bom_qty:
                if stock_entry_qty:
                    # frappe.msgprint(f"Quantity difference detected for item {item_code}: BOM qty = {bom_qty}, Stock Entry qty = {stock_entry_qty}")

                    # ======== Change ==============
                    # # # # Delete item_code with different quantity in Stock Entry
                    frappe.db.delete("Stock Entry Detail", {"parent": doc.name, "item_code": item_code, "is_scrap_item": 1})

                    # frappe.msgprint(_(f"***  Delete item_code {item_code} with different quantity in Stock Entry ***"), alert=True)
                    # # frappe.msgprint(_(f"***  Delete item_code {item_code} with different quantity in Stock Entry ***"))

                    # ======== Change ==============
                    # frappe.db.sql("""
                    #             UPDATE `tabStock Entry Detail`
                    #             SET qty = %(qty)s, basic_rate = %(basic_rate)s
                    #             WHERE parent = %(parent)s AND item_code = %(item_code)s
                    #         """, {"qty": bom_qty, "basic_rate": bom_rate, "parent": doc.name, "item_code": item_code})
                    #
                    # frappe.msgprint(
                    #     f"====_____==== Updated item {item_code} in Stock Entry with new quantity {bom_qty}  ,,,, stock_entry_qty {stock_entry_qty}",
                    #     alert=True)
                    # # frappe.msgprint(f"====_____==== Updated item {item_code} in Stock Entry with new quantity {bom_qty}  ,,,, stock_entry_qty {stock_entry_qty}")


        # frappe.msgprint(str(bom_check_detail) , alert=True)
        # frappe.msgprint(str(bom_check_info) , alert=True)

        item_count = {}
        for item in bom_scrap_items:
            key = (item["item_code"], item["item_name"], item["stock_qty"], item["rate"], item["stock_uom"], item["standard_deviation_a_010"])
            if key in item_count:
                item_count[key] += 1
            else:
                item_count[key] = 1

        # frappe.msgprint(str(item_count), alert=True)
        # frappe.msgprint(str(item_count))

        # Loop through item_count to handle items with count > 1
        for key, count in item_count.items():
            item_code, item_name, stock_qty, rate, stock_uom, standard_deviation_a_010 = key
            # frappe.msgprint(str(type(count)))
            # frappe.msgprint(str(count))

            # # calc_stock_qty = stock_qty / calc_a_test
            # calc_stock_qty = ( stock_qty * qty_to_manufacture_work_order_data )

            # # ============ Quantity Separated ==============
            # # calc_stock_qty = stock_qty / calc_a_test
            # if qty_to_material_transferred_for_manufacturing != 0:
            #     calc_stock_qty = (stock_qty * qty_to_material_transferred_for_manufacturing)
            # else:
            #     calc_stock_qty = (stock_qty * qty_to_manufacture_work_order_data)


            # # ============ Quantity Calculation ==============
            # total_qty = qty_to_manufacture_work_order_data + qty_to_material_transferred_for_manufacturing

            # Step 2: Calculate the sum of 'qty_to_produced_qty' and 'qty_to_process_loss_qty'
            total_produced_and_loss_qty = qty_to_produced_qty + qty_to_process_loss_qty

            # Step 3: Subtract the sum of 'qty_to_produced_qty' and 'qty_to_process_loss_qty' from 'qty_to_material_transferred_for_manufacturing'
            remaining_material_qty = qty_to_material_transferred_for_manufacturing - total_produced_and_loss_qty

            # Step 4: Calculate Qty To Manufacture
            # ============ Quantity Separated ==============
            # Step 4: Calculate Qty To Manufacture using the remaining material quantity if it's not zero
            if remaining_material_qty > 0:
                if qty_to_material_transferred_for_manufacturing != 0:
                    calc_stock_qty = (stock_qty * remaining_material_qty)
                else:
                    calc_stock_qty = (stock_qty * qty_to_manufacture_work_order_data)
            else:
                calc_stock_qty = 0




            # ======== Change ==============
            # if count > 1:
            if count >= 1 and key in item_count:
                # frappe.msgprint(f"Duplicating item {item_code} {count} times in Stock Entry Detail", alert=True)

                # ======== Change ==============
                # for idx in range(count - 1):
                for idx in range(count):
                    # frappe.msgprint(f"Duplicating {item_code} {idx + 2} times", alert=True)

                    try:
                        basic_rate = float(rate)

                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                            """

                        params = {
                            "parent": doc.name,
                            "item_code": item_code,
                            "qty": calc_stock_qty,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost * calc_stock_qty,
                            "amount": bom_total_cost * calc_stock_qty,
                            "uom": stock_uom,
                            "stock_uom": stock_uom,
                            "bom_no": bom_no,
                            "item_name": item_name,
                            "standard_deviation_a_020": standard_deviation_a_010,
                            "t_warehouse": scrap_warehouse_value
                        }

                        frappe.db.sql(query, params)
                        # frappe.msgprint("Record inserted successfully", alert=True)
                    except Exception as e:
                        frappe.msgprint(f"Error occurred: {e}")

        frappe.db.set_value("Stock Entry", doc.name, "bom_check", 1)

        # # doc.save(ignore_permissions=True)
        # # frappe.db.commit()
        doc.reload()
        frappe.msgprint(_("Stock Entry items updated successfully."), alert=True)

        # ======== END IF Condition Check  =============


        frappe.msgprint(_("Successfully START DB"), alert=True)


        #  SELECT * FROM `tabStock Entry Detail` WHERE parent="MAT-STE-2024-00042";

        #  ==================== Start Raw Material  ============================

        # Retrieve Raw Material From Work Order document
        raw_material_items_work_order = frappe.get_all(
            "Work Order Item",
            filters={"parent": doc.work_order},
            fields=["item_code", "item_name", "source_warehouse", "required_qty", "rate", "transferred_qty",
                    "consumed_qty", "returned_qty", "available_qty_at_source_warehouse",
                    "available_qty_at_wip_warehouse"]
        )

        raw_material_item_code = raw_material_items_work_order[0].get('item_code')
        raw_material_item_name = raw_material_items_work_order[0].get('item_name')
        # frappe.msgprint(f"Item Code: {raw_material_item_code} , Name: {raw_material_item_name}")

        # Retrieve Raw Material From Work Order document
        warehouse_work_order = frappe.get_all(
            "Work Order",
            filters={"name": doc.work_order},
            fields=["source_warehouse", "wip_warehouse", "fg_warehouse", "scrap_warehouse"]
        )

        wip_warehouse = warehouse_work_order[0].get('wip_warehouse')
        # frappe.msgprint(str("------=========------"))
        # frappe.msgprint(str(wip_warehouse))
        #
        # frappe.msgprint(str(raw_material_items_work_order))
        # frappe.msgprint(str("------------------------"))
        # frappe.msgprint(str(warehouse_work_order))
        #

        bom_item_detail = frappe.get_all(
            "BOM Item",
            filters={"parent": bom_no,},
            fields=["item_code", "rate", "uom"],
        )

        # bom_item_detail = frappe.get_all(
        #     "BOM Item",
        #     filters={"parent": bom_no, "item_code": item_code },
        #     fields=["rate"],
        # )

        bom_item_item_code = bom_item_detail[0].get('item_code')
        bom_item_rate = bom_item_detail[0].get('rate')
        bom_item_uom = bom_item_detail[0].get('uom')


        # # Get the items from the Stock Entry
        stock_entry_items = frappe.get_all(
            "Stock Entry Detail",
            filters={"parent": doc.name},
            fields=["item_code", "qty", "basic_rate", "is_finished_item", "is_scrap_item"]
        )

        for stock_entry_detail_check_detail in stock_entry_items:
            stock_entry_item_code = stock_entry_detail_check_detail.get('item_code')
            stock_entry_item_qty = stock_entry_detail_check_detail.get('qty')
            stock_entry_item_basic_rate = stock_entry_detail_check_detail.get('basic_rate')
            stock_entry_item_is_finished_item = stock_entry_detail_check_detail.get('is_finished_item')
            stock_entry_item_is_scrap_item = stock_entry_detail_check_detail.get('is_scrap_item')

            # frappe.msgprint(f"Item Code: {stock_entry_item_code} , Qty {stock_entry_item_qty}"
            #                 f", Basic Rate {stock_entry_item_basic_rate}, "
            #                 f"is_finished_item {stock_entry_item_is_finished_item}"
            #                 f", is_scrap_item {stock_entry_item_is_scrap_item}")

            if not (raw_material_item_code == stock_entry_item_code and
                    stock_entry_item_is_finished_item == 1 and stock_entry_item_is_scrap_item == 1):
                # calc_a_test = (bom_production_item_check_info / stock_entry_item_qty)
                # frappe.msgprint(str("True"))

                frappe.db.delete(
                    "Stock Entry Detail",
                    {
                        "parent": doc.name,
                        "item_code": stock_entry_item_code,
                        "is_finished_item": 0,
                        "is_scrap_item": 0
                    }
                )

        item_count_dic = {}
        for item in raw_material_items_work_order:
            # key = (item["item_code"], item["item_name"], item["required_qty"], item["amount"],
            #        item["transferred_qty"], item["consumed_qty"], item["returned_qty"])

            key = (item["item_code"], item["item_name"], item["required_qty"], item["rate"],
                   item["transferred_qty"], item["consumed_qty"], item["returned_qty"])
            if key in item_count_dic:
                item_count_dic[key] += 1
            else:
                item_count_dic[key] = 1

        # frappe.msgprint(str(item_count), alert=True)
        # # frappe.msgprint(str(item_count))


        # #     IFNULL(MAX(idx), 0) + 1 AS new_idx,
        # #     %(idx)s,  "idx": idx,
        # idx = 1

        # Loop through item_count to handle items with count > 1
        for key, count in item_count_dic.items():
            # item_code, item_name, required_qty, amount, transferred_qty, consumed_qty, returned_qty = key
            item_code, item_name, required_qty, rate, transferred_qty, consumed_qty, returned_qty = key


            # # ============ Quantity Separated ==============
            # # Determine the quantity to use
            # qty_to_use = required_qty if transferred_qty == 0 else transferred_qty


            # ============ Quantity Separated ==============
            # Determine the quantity to use by subtracting 'transferred_qty' from 'consumed_qty' if both have data

            if transferred_qty and consumed_qty:
                qty_to_use = transferred_qty - consumed_qty
            else:
                qty_to_use = required_qty if transferred_qty == 0 else transferred_qty

            # frappe.msgprint(str(type(count)))
            # frappe.msgprint(str(count))
            #
            # # calc_stock_qty = stock_qty / calc_a_test

            # frappe.msgprint(str(rate))
            # # ======== Change ==============
            # # if count > 1:
            if count >= 1 and key in item_count_dic:
                # frappe.msgprint(f"Duplicating item {item_code} {count} times in Stock Entry Detail", alert=True)

                # # ======== Change ==============
                # # for idx in range(count - 1):
                # for idx in range(count):
                #     # frappe.msgprint(f"Duplicating {item_code} {idx + 2} times", alert=True)

                try:
                    # # basic_rate = float(rate)
                    # idx = 1
                    # basic_rate = float(rate)
                    basic_rate = float(bom_item_rate)

                    query = """
                            INSERT INTO `tabStock Entry Detail`
                            (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_scrap_item, is_finished_item,conversion_factor, item_name, standard_deviation_a_020, s_warehouse)
                            SELECT
                                IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                %(parent)s,
                                %(item_code)s,
                                CONCAT('djsraw', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                %(qty)s,
                                %(basic_rate)s,
                                %(valuation_rate)s,
                                %(basic_amount)s,
                                %(amount)s,
                                %(uom)s,
                                %(stock_uom)s,
                                'Stock Entry',
                                'items',
                                0,
                                0,
                                1,
                                %(item_name)s,
                                %(standard_deviation_a_020)s,
                                %(s_warehouse)s
                            FROM
                                `tabStock Entry Detail`
                            WHERE parent = %(parent)s;
                        """

                    params = {
                        "parent": doc.name,
                        "item_code": item_code,
                        "qty": qty_to_use,
                        "basic_rate": basic_rate,
                        "valuation_rate": bom_item_rate,
                        "basic_amount": bom_item_rate * qty_to_use,
                        "amount": bom_item_rate * qty_to_use,
                        "uom": bom_item_uom,
                        "stock_uom": bom_item_uom,
                        "item_name": item_name,
                        "standard_deviation_a_020": bom_production_standard_deviation_a_001,
                        "s_warehouse": wip_warehouse
                    }

                    frappe.db.sql(query, params)
                    # idx += 1
                    # # frappe.msgprint("Record inserted successfully", alert=True)

                    # # ============= ** { Change Raw Material Cost } ** ===============
                    #
                    # frappe.db.sql("""
                    #                         UPDATE `tabStock Entry Detail`
                    #                         SET
                    #                             basic_rate = %s,
                    #                             valuation_rate = %s,
                    #                             basic_amount = qty * %s,
                    #                             amount = qty * %s
                    #                         WHERE parent = %s AND item_code = %s
                    #                     """, (
                    # flt(bom_item_rate), flt(bom_item_rate), flt(bom_item_rate), flt(bom_item_rate), doc, item_code))
                    #
                    # frappe.db.commit()
                    #
                    # frappe.msgprint(" -- Valuation Rate Updated successfully", alert=True)
                    # # ============= ** { Change Raw Material Cost } ** ===============


                except Exception as e:
                    frappe.msgprint(f"Error occurred: {e}")
        # idx += 1

        #  ==================== End Raw Material  ==============================

        # frappe.msgprint(_(str(bom_production_standard_deviation_a_001)), alert=True)
        frappe.msgprint(_("Successfully END DB"), alert=True)

    else:
        pass

    # # Call the get_stock_and_rate method on the Stock Entry instance
    # doc.get_stock_and_rate()
    # frappe.msgprint(_("Update Rate and Availability completed successfully."), alert=True)
    # # doc.save()


#  ************ ===============  ****************

#  ===============   END update_stock_entry_items  ====================




# ========================================================================
# ========================================================================


# -----------------------------------------------------
# -----------------------------------------------------

@frappe.whitelist(allow_guest=True)
def move_data_from_production_items_table_to_scrap_items(doc, method=None):
    try:
        # Parse the JSON string
        doc_dict = frappe.parse_json(doc) if isinstance(doc, str) else doc
        production_items = doc_dict.get('production_items_a_001')

        if not production_items:
            return

        # Clear existing scrap_items before adding new data
        doc.scrap_items = []

        for item in production_items:
            scrap_item_data = {
                'item_code': item.get('item_code'),
                'item_name': item.get('item_name'),
                'stock_qty': item.get('stock_qty'),
                'rate': item.get('rate'),
                'amount': item.get('amount'),
                'stock_uom': item.get('stock_uom'),
                'base_rate': item.get('base_rate'),
                'base_amount': item.get('base_amount'),
                'standard_deviation_a_010': item.get('standard_deviation_a_010')
            }
            doc.append('scrap_items', scrap_item_data)

        # Set the 'scrap_items' field in the 'BOM' document
        frappe.db.set_value("BOM", doc.name, 'scrap_items', doc.scrap_items, update_modified=False)
        frappe.db.commit()
        doc.reload()
        frappe.msgprint("Production Items have been created successfully!", alert=True)
    except frappe.ValidationError as e:
        frappe.msgprint(str(e), alert=True)
    except Exception as ex:
        pass
        # frappe.msgprint(f"Error: {str(ex)}", alert=True)

# -----------------------------------------------------

# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================

@frappe.whitelist(allow_guest=True)
def calc_qty(doc_name, method=None):
    try:
        # Fetch the BOM document
        doc = frappe.get_doc("BOM", doc_name)

        # FG_Item = doc.quantity
        # doc.calc_qty_a_001 = FG_Item

        # bom_no = doc.name
        # if not bom_no:
        #     frappe.msgprint("BOM No is missing in the Stock Entry.", alert=True)
        #     return
        #
        # # # BOM document
        # # bom_scrap_items = frappe.get_all(
        # #     "BOM Scrap Item",
        # #     filters={"parent": bom_no},
        # #     fields=["item_code", "stock_qty"]
        # # )
        # #
        # # # Create a dictionary to map item_code to total quantity in BOM Scrap Items
        # # bom_scrap_dict = {}
        # # for item in bom_scrap_items:
        # #     if item["item_code"] in bom_scrap_dict:
        # #         bom_scrap_dict[item["item_code"]] += item["stock_qty"]
        # #     else:
        # #         bom_scrap_dict[item["item_code"]] = item["stock_qty"]
        # #
        # # total_scrap_qty = sum(bom_scrap_dict.values())
        # # # doc.total_scrap_qty = total_scrap_qty

        # doc.total_production_qty = total_production_qty


        # # doc.calc_qty_a_001 = FG_Item + doc.total_scrap_qty
        # doc.calc_qty_a_001 = FG_Item + total_production_qty
        # # # Calculate and update calc_qty_a_001
        # # total_calc_a = FG_Item + doc.total_scrap_qty

        # =========================================
        FG_Item = doc.quantity
        bom_no = doc.name

        # BOM document
        bom_production_items = frappe.get_all(
            "BOM Production Items",
            filters={"parent": bom_no},
            fields=["item_code", "stock_qty"]
        )

        # Create a dictionary to map item_code
        bom_production_dict = {}
        for item in bom_production_items:
            if item["item_code"] in bom_production_dict:
                bom_production_dict[item["item_code"]] += item["stock_qty"]
            else:
                bom_production_dict[item["item_code"]] = item["stock_qty"]

        total_production_qty = sum(bom_production_dict.values())


        total_calc = FG_Item + total_production_qty
        doc.calc_qty_a_001 = total_calc

        # frappe.msgprint("Calculate Qty (Finished Good & Production Items)!", alert=True)

        # # frappe.db.set_value("BOM", doc.name, "calc_qty_a_001", total_calc_a)
        # frappe.db.set_value("BOM", doc.name, "calc_qty_a_001", total_calc)

        # # # Update calc_qty_a_001 field in BOM
        frappe.db.sql("""
                    UPDATE `tabBOM`
                    SET calc_qty_a_001 = %s
                    WHERE name = %s
                """, (total_calc, doc.name))

        # Commit the transaction
        frappe.db.commit()

        # frappe.msgprint(str(total_calc), alert=True)
        frappe.msgprint("Calculate Qty (Finished Good & Production Items)!", alert=True)
    except frappe.ValidationError as e:
        frappe.msgprint(str(e), alert=True)
    except Exception as ex:
        pass



# ========================================================================
# ========================================================================



# ========================================================================
# ========================================================================

@frappe.whitelist(allow_guest=True)
def changed_the_doc_name(doc_name, method=None):
    try:
        # Fetch the BOM document
        doc = frappe.get_doc("BOM", doc_name)


        # ======================================

        bom_no_data = doc.name
        # BOM bom_description_data
        bom_description_data = frappe.get_all(
            "BOM",
            filters={"name": bom_no_data},
            fields=["bom_description_a_001", "name"]
        )

        # # Select in BOM
        # bom_description_data = frappe.db.sql("""
        #     SELECT bom_description_a_001 FROM `tabBOM`
        #     WHERE name = %s
        # """, (doc.name,), as_dict=True)
        #
        # # Check if the result is not empty
        # if bom_description_data:
        #     bom_description = bom_description_data[0].get('bom_description_a_001')
        #     frappe.msgprint(msg=bom_description, alert=True)
        # else:
        #     frappe.msgprint(msg="No BOM found with the given name.", alert=True)
        #
        # # # Commit the transaction
        # # frappe.db.commit()

        # Ensure that at least one record is found
        if bom_description_data:
            bom_description_data_info = bom_description_data[0].get("bom_description_a_001")
        else:
            pass

        # # # Optionally set a value in the BOM document if needed
        # frappe.db.set_value("BOM", bom_no_data, "name", bom_description_data_info)

        # # Rename the BOM document
        # frappe.rename_doc(doctype, old_name, new_name, merge=False)
        frappe.rename_doc("BOM", bom_no_data, bom_description_data_info, merge=False)

        # Display the bom_description in an alert
        frappe.msgprint(str(bom_description_data_info), alert=True)

        # # Update the name in BOM
        # frappe.db.sql("""
        #     UPDATE `tabBOM`
        #     SET name = %s
        #     WHERE name = %s
        # """, (bom_description_data_info, doc.name))
        #
        # # Commit the transaction
        # frappe.db.commit()

        # Display a success message
        frappe.msgprint(msg="Changed the Doc Name", alert=True)


    except frappe.ValidationError as e:
        frappe.msgprint(str(e), alert=True)
    except Exception as ex:
        pass



# ========================================================================
# ========================================================================





# # ========================================================================
# # ========================================================================







# # ========================================================================
# # ========================================================================


# # ========================================================================
# # ========================================================================


# ========================================================================
# ========================================================================

@frappe.whitelist(allow_guest=True)
def mod_qty(doc, method=None):
    try:
        bom_no = doc.bom_no
        # frappe.msgprint(str(bom_no))
        if not bom_no:
            frappe.msgprint("BOM No is missing in the Work Order.", alert=True)
            return

        bom_work_order = frappe.get_all(
            "BOM Item",
            filters={"parent": bom_no},
            fields=["item_code", "qty"]
        )

        for item in bom_work_order:
            item_code_bom = item["item_code"]
            item_qty_bom = item["qty"]

            # frappe.msgprint(_("Item Code: {0}, Quantity: {1}").format(item_code_bom, item_qty_bom))
            # frappe.msgprint("========")

        doc_name = doc.name
        bom_no = doc.get("bom_no")

        if not bom_no:
            frappe.msgprint(_("BOM No is missing in the document."), alert=True)
            return

        # Fetch the required items for the work order
        bom_required_items = frappe.get_all(
            "Work Order Item",
            filters={"parent": doc_name},
            fields=["item_code", "required_qty", "name"]
        )

        if not bom_required_items:
            frappe.msgprint(_("No Work Order Items found for Work Order: {0}").format(doc_name), alert=True)
            return

        # Fetch BOM items related to the BOM number
        bom_work_order = frappe.get_all(
            "BOM Item",
            filters={"parent": bom_no},
            fields=["item_code", "qty"]
        )

        if not bom_work_order:
            frappe.msgprint(_("No BOM Items found for BOM No: {0}").format(bom_no), alert=True)
            return

        # Create a dictionary for quick lookup
        bom_items_dict = {item["item_code"]: item["qty"] for item in bom_work_order}

        # Iterate through work order items and update the required quantity
        for work_order_item in bom_required_items:
            item_code = work_order_item["item_code"]
            required_qty = work_order_item["required_qty"]
            name_data = work_order_item["name"]

            if item_code in bom_items_dict:
                item_qty_bom = bom_items_dict[item_code]
                new_required_qty = item_qty_bom * doc.qty

                # Update the required_qty field in Work Order Item
                frappe.db.set_value(
                    "Work Order Item",
                    doc.name,
                    "required_qty",
                    new_required_qty
                )

                frappe.msgprint(
                    f"Updated: Item Code: {item_code}, New Required Quantity: {new_required_qty}",
                    alert=True
                )

                required_qty = new_required_qty

                # # Attempt to update using set_value
                # frappe.db.set_value(
                #     "Work Order Item",
                #     {"parent": doc_name, "item_code": item_code},
                #     'required_qty',
                #     new_required_qty,
                #     update_modified=False
                # )
                # frappe.db.commit()
                # frappe.msgprint(f"Updated: Item Code: {item_code}, New Required Quantity: {new_required_qty}",
                #                 alert=True)
                #
                # # frappe.db.sql("""
                # #             UPDATE `tabWork Order Item`
                # #             SET required_qty = %s
                # #             WHERE parent = %s AND item_code = %s
                # #         """, (new_required_qty, doc_name, item_code))

                # # Using frappe.db.sql
                # query = f"""
                #     UPDATE `tabWork Order Item`
                #     SET required_qty = {new_required_qty}
                #     WHERE parent = '{doc_name}' AND item_code = '{item_code}';
                # """

                # # Using frappe.db.sql
                # query = f"""
                #                     UPDATE `tabWork Order Item`
                #                     SET data_qty_a_001 = {new_required_qty}
                #                     WHERE parent = '{doc_name}' AND item_code = '{item_code}';
                #                 """

                # Using frappe.db.sql
                query = f"""
                    UPDATE `tabWork Order Item`
                    SET data_qty_a_001 = '{new_required_qty}'
                    WHERE name = '{name_data}' AND parent = '{doc_name}' AND item_code = '{item_code}';
                """

                # frappe.db.set_value("Work Order Item", doc.name, "data_qty_a_001", new_required_qty)

                frappe.db.set_value("Work Order Item", doc.name, "data_qty_a_001", 44)

                # # Update using frappe.db.set_value
                # frappe.db.set_value(
                #     "Work Order Item",
                #     {"name": name_data, "parent": doc_name, "item_code": item_code},
                #     "data_qty_a_001",
                #     new_required_qty
                # )
                frappe.db.commit()

                try:
                    frappe.db.sql(query)
                    frappe.db.commit()

                    frappe.msgprint(f"Updated: Item Code: {item_code}, New Required Quantity: {new_required_qty}",
                                    alert=True)
                    frappe.msgprint(f"{query}",alert=True)
                except Exception as e:
                    frappe.msgprint(f"Error updating database: {e}", alert=True)


    #         # # # # Commit changes to the database
    #         # # frappe.db.commit()
    #         # # # doc.save(ignore_permissions=True)
    #         #
    #         # frappe.db.delete("tabWork Order Item", {"parent": doc.name, "item_code": item_code})
    #
    #     # Fetch updated Work Order to ensure it reflects the changes
    #     updated_doc = frappe.get_doc("Work Order", doc_name)
    #     updated_doc.reload()
    #
    #     # frappe.msgprint(_("Updated required quantities for Work Order: {0}").format(doc_name))
    # #
    # #     # ==========================================================================
    # #     # ==========================================================================
    # #     # ==========================================================================
    #
    # try:
    #     bom_no = doc.bom_no
    #     # frappe.msgprint(str(bom_no))
    #     if not bom_no:
    #         frappe.msgprint("BOM No is missing in the Work Order.", alert=True)
    #         return
    #
    #     bom_work_order = frappe.get_all(
    #         "BOM Item",
    #         filters={"parent": bom_no},
    #         fields=["item_code", "qty"]
    #     )
    #
    #     for item in bom_work_order:
    #         item_code_bom = item["item_code"]
    #         item_qty_bom = item["qty"]
    #
    #         # frappe.msgprint(_("Item Code: {0}, Quantity: {1}").format(item_code_bom, item_qty_bom))
    #         # frappe.msgprint("========")
    #
    #     doc_name = doc.name
    #     bom_no = doc.get("bom_no")
    #
    #     if not bom_no:
    #         frappe.msgprint(_("BOM No is missing in the document."), alert=True)
    #         return
    #
    #     # Fetch the required items for the work order
    #     bom_required_items = frappe.get_all(
    #         "Work Order Item",
    #         filters={"parent": doc_name},
    #         fields=["item_code", "required_qty"]
    #     )
    #
    #     if not bom_required_items:
    #         frappe.msgprint(_("No Work Order Items found for Work Order: {0}").format(doc_name), alert=True)
    #         return
    #
    #     # Fetch BOM items related to the BOM number
    #     bom_work_order = frappe.get_all(
    #         "BOM Item",
    #         filters={"parent": bom_no},
    #         fields=["item_code", "qty"]
    #     )
    #
    #     if not bom_work_order:
    #         frappe.msgprint(_("No BOM Items found for BOM No: {0}").format(bom_no), alert=True)
    #         return
    #
    #     # Create a dictionary for quick lookup
    #     bom_items_dict = {item["item_code"]: item["qty"] for item in bom_work_order}
    #
    #     # # Iterate through work order items and update the required quantity
    #     # for work_order_item in bom_required_items:
    #     #     item_code = work_order_item["item_code"]
    #     #     if item_code in bom_items_dict:
    #     #         item_qty_bom = bom_items_dict[item_code]
    #     #         new_required_qty = item_qty_bom * doc.qty
    #     #
    #     #         # Attempt to update using set_value
    #     #         frappe.db.set_value(
    #     #             "Work Order Item",
    #     #             {"parent": doc_name, "item_code": item_code},
    #     #             'required_qty',
    #     #             new_required_qty,
    #     #             update_modified=False
    #     #         )
    #     #         frappe.db.commit()
    #     #         frappe.msgprint(f"Updated: Item Code: {item_code}, New Required Quantity: {new_required_qty}",
    #     #                         alert=True)
    #     #
    #     #         frappe.db.sql("""
    #     #                     UPDATE `tabWork Order Item`
    #     #                     SET required_qty = %s
    #     #                     WHERE parent = %s AND item_code = %s
    #     #                 """, (new_required_qty, doc_name, item_code))
    #     #         frappe.db.commit()
    #     #         frappe.msgprint(f"Fallback Updated: Item Code: {item_code}, New Required Quantity: {new_required_qty}",
    #     #                         alert=True)
    #
    #     # # # Perform the delete operation
    #     # frappe.db.delete("Work Order Item", {"parent": doc_name})
    #     # frappe.msgprint(_("Deleted existing Work Order Items for Work Order: {0}").format(doc_name), alert=True)
    #     #
    #     # frappe.db.commit()
    #
    #
    #     # # # Add or Update items based on BOM
    #     # try:
    #     #     for bom_item in bom_work_order:
    #     #         item_code = bom_item["item_code"]
    #     #         item_qty_bom = bom_item["qty"]
    #     #         new_required_qty = item_qty_bom * doc.qty
    #     #
    #     #         # Insert new record into Work Order Item
    #     #         new_item = frappe.get_doc({
    #     #             "doctype": "Work Order Item",
    #     #             "parent": doc_name,
    #     #             "parentfield": "required_items",
    #     #             "parenttype": "Work Order",
    #     #             "item_code": item_code,
    #     #             "required_qty": new_required_qty
    #     #         })
    #     #         new_item.insert(ignore_permissions=True)
    #     #
    #     #
    #     #         # Print item code and updated required quantity
    #     #         frappe.msgprint(f"Item Code: {item_code}, New Required Quantity: {new_required_qty}", alert=True)
    #     #
    #     #     # Commit the changes
    #     #     frappe.db.commit()
    #     # except Exception as e:
    #     #     frappe.throw(_("Failed to add or update items for Work Order: {0}. Error: {1}").format(doc_name, str(e)))
    #
    #
    #
    #         # # # # Commit changes to the database
    #         # # frappe.db.commit()
    #         # # # doc.save(ignore_permissions=True)
    #         #
    #         # frappe.db.delete("tabWork Order Item", {"parent": doc.name, "item_code": item_code})
    #
    #     # Fetch updated Work Order to ensure it reflects the changes
    #     updated_doc = frappe.get_doc("Work Order", doc_name)
    #     updated_doc.reload()
    #
    #     # frappe.msgprint(_("Updated required quantities for Work Order: {0}").format(doc_name))
    #
    #     # ==========================================================================
    #     # ==========================================================================
    #     # ==========================================================================


    except frappe.ValidationError as e:
        frappe.msgprint(str(e), alert=True)
    except Exception as ex:
        pass



# ========================================================================
# ========================================================================
# ========================================================================
# ========================================================================






# ========================================================================
# ========================================================================

#  ==== Fetch data from items table - Function to select batch and serial number ====


@frappe.whitelist()
def get_batch_data(item_code=None, warehouse=None, batch_id=None):
    conditions = []

    # Check if columns exist in the Batch table
    columns = frappe.db.sql("SHOW COLUMNS FROM `tabBatch`", as_dict=True)
    column_names = [col['Field'] for col in columns]

    if batch_id:
        conditions.append(f"batch_id = '{batch_id}'")

    if item_code and 'item_code' in column_names:
        conditions.append(f"item_code = '{item_code}'")

    if warehouse and 'warehouse' in column_names:
        conditions.append(f"warehouse = '{warehouse}'")

    condition_str = " AND ".join(conditions) if conditions else "1=1"

    # Query the Batch table
    query = f"""
        SELECT
            name AS batch_name,
            batch_id,
            batch_qty
        FROM `tabBatch`
        WHERE {condition_str}
    """

    result = frappe.db.sql(query, as_dict=True)
    return result
# =======================================

@frappe.whitelist()
def fetch_batch_numbers(item_code):
    filters = {'item': item_code}

    batches = frappe.get_all('Batch',
                             filters=filters,
                             fields=['batch_id', 'batch_qty'])
    return batches



# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================



# ===========================================================
# ===========================================================
# ======= Validation Qty in BOM (Standard Deviation) ==================


@frappe.whitelist()
def validate_qty_in_bom_standard_deviation(bom_items, selected_item_code=None, selected_idx=None):
    """
    Validate the quantity in BOM (Bill of Materials) based on standard deviation.

    Parameters:
    bom_items (str): JSON string representing the list of items in the BOM. Each item
                     should be a dictionary with 'item_code', 'qty', and 'standard_deviation_a_020'.
    selected_item_code (str, optional): Item code to filter BOM items.
    selected_idx (int, optional): Index to filter BOM items.

    Returns:
    dict: A dictionary with item indices as keys and a boolean indicating if the quantity
          is within the allowable range based on standard deviation percentage.
    """
    import json
    import frappe

    try:
        # Parse JSON strings
        bom_items = json.loads(bom_items)
        selected_idx = int(selected_idx) if selected_idx else None
        selected_item_code = json.loads(selected_item_code) if selected_item_code else None

        # Validation result dictionary
        validation_result = {}

        # Get new_qty from the form dict and convert it to float
        new_qty = float(frappe.form_dict.get('new_qty', 0))

        # Validate each item
        for item in bom_items:
            idx = item.get('idx')
            item_code = item.get('item_code')
            if selected_idx is not None and selected_item_code:
                if idx != selected_idx or item_code != selected_item_code:
                    continue
            elif selected_idx is not None:
                if idx != selected_idx:
                    continue
            elif selected_item_code:
                if item_code != selected_item_code:
                    continue

            qty = float(item.get('qty', 0))
            std_dev_percentage = float(item.get('standard_deviation_a_020', 0))

            # Calculate allowable range
            std_dev_value = qty * (std_dev_percentage / 100)
            lower_bound = qty - std_dev_value
            upper_bound = qty + std_dev_value

            # Validate if the new quantity is within the allowable range
            is_valid = lower_bound <= new_qty <= upper_bound
            validation_result[idx] = is_valid

            # If the new quantity is outside the allowable range, print a message
            if not is_valid:
                frappe.msgprint(
                    f"Quantity for item with idx {idx} and item_code {item_code} exceeds allowable range. Allowed: {lower_bound} - {upper_bound}, Provided: {new_qty}",alert=True
                )

        # Optionally, display selected BOM item in JSON format
        if selected_idx is not None and selected_item_code:
            selected_item = next((item for item in bom_items if item.get('idx') == selected_idx and item.get('item_code') == selected_item_code), None)
        elif selected_idx is not None:
            selected_item = next((item for item in bom_items if item.get('idx') == selected_idx), None)
        elif selected_item_code:
            selected_item = next((item for item in bom_items if item.get('item_code') == selected_item_code), None)
        else:
            selected_item = None

        if selected_item:
            selected_item_json = json.dumps(selected_item, indent=2)
            # frappe.msgprint(f"<pre>{selected_item_json}</pre>")
        else:
            frappe.msgprint(f"No selected item index or item code provided or item not found.", alert=True)

    except (json.JSONDecodeError, TypeError, ValueError) as e:
        frappe.msgprint(f"Error parsing JSON data: {e}", alert=True)
        return {}

    return validation_result



# # ====================================



# #  ======  updates the quantity of a specific item in a Stock Entry  ========
#
#
# @frappe.whitelist()
# def update_item_qty(stock_entry_name, item_code, idx, new_qty):
#     stock_entry = frappe.get_doc("Stock Entry", stock_entry_name)
#
#     for item in stock_entry.items:
#         if item.item_code == item_code and item.idx == idx:
#             item.qty = new_qty
#             stock_entry.save()
#             return True
#
#     return False






# ===========================================================
# ===========================================================










# ===========================================================
# ===========================================================
# ===== Check if stock entry type is Manufacture or Material Transfer for Manufacture =========
# ===== Check if either serial_and_batch_bundle or batch_no is not empty =========



# @frappe.whitelist()
# def check_batch_bundle_and_batch_no(doc, method):
#     # Check if stock entry type is Manufacture or Material Transfer for Manufacture
#     # if doc.stock_entry_type in ['Manufacture', 'Material Transfer for Manufacture']:
#     if doc.stock_entry_type in ['Material Transfer for Manufacture']:
#         for item in doc.items:
#             # Check if serial_and_batch_bundle is empty or batch_no is empty
#             if not item.serial_and_batch_bundle and not item.batch_no:
#                 frappe.msgprint(
#                     _("Row {0}: Either ( Batch Bundle or Batch No ) must be provided.").format(item.idx),
#                     indicator='red',
#                     alert=True
#                 )
#                 raise frappe.ValidationError(_("Validation Error"))





# =========== Ignore this Error =================
@frappe.whitelist()
def check_batch_bundle_and_batch_no(doc, method):
    # # Check if stock entry type is Manufacture or Material Transfer for Manufacture
    # # if doc.stock_entry_type in ['Manufacture', 'Material Transfer for Manufacture']:

    if doc.stock_entry_type in ['Material Transfer for Manufacture']:
        for item in doc.items:
            pass

            # # Check if serial_and_batch_bundle is empty or batch_no is empty
            # if not item.serial_and_batch_bundle and not item.batch_no:
            #     frappe.msgprint(
            #         _("Row {0}: Either ( Batch Bundle or Batch No ) must be provided.").format(item.idx),
            #         indicator='red',
            #         alert=True
            #     )
            #     raise frappe.ValidationError(_("Validation Error"))









# ======== START create_serial_and_batch_bundles  ========







#
# @frappe.whitelist(allow_guest=False)
# def create_serial_and_batch_bundles(doc_name, method=None):
#     doc = frappe.get_doc("Stock Entry", doc_name)
#     bundle_map = {}
#
#     # # check_update_create_batch_bundles = frappe.get_all(
#     # #     "Stock Entry",
#     # #     filters={"name": doc.name},
#     # #     fields=["update_create_batch_bundles"]
#     # # )
#     #
#     # # Query to check the column value
#     # query = """
#     #         SELECT update_create_batch_bundles
#     #         FROM `tabStock Entry`
#     #         WHERE name = %s
#     #     """
#     # check_update_create_batch_bundles = frappe.db.sql(query, (doc_name,), as_dict=True)
#     #
#     # # if not check_update_create_batch_bundles:
#     # #     frappe.throw(f'No Stock Entry found with name: {doc_name}')
#     #
#     # update_create_batch_bundles_info = check_update_create_batch_bundles[0].get('update_create_batch_bundles', 0)
#     #
#     # frappe.msgprint(str(update_create_batch_bundles_info), alert=True)
#
#     # # frappe.msgprint(str(update_create_batch_bundles_info), alert=True)
#     #
#     # if update_create_batch_bundles_info != 1:
#
#     if doc.stock_entry_type == 'Material Transfer for Manufacture':
#         for item in doc.items:
#             # warehouse = item.get('t_warehouse')
#             warehouse = item.get('s_warehouse')
#             if warehouse:
#                 batch_no = get_fifo_batch_no(item.item_code)
#                 next_serial_number = generate_next_serial_number()
#
#                 bundle = frappe.get_doc({
#                     'doctype': 'Serial and Batch Bundle',
#                     'item_code': item.item_code,
#                     'qty': item.qty,
#                     'name': next_serial_number,
#                     'status': 'Draft',
#                     'type_of_transaction': 'Outward',
#                     'voucher_type': 'Stock Entry',
#                     'voucher_no': doc.name,
#                     'item_name': item.item_name,
#                     'warehouse': warehouse
#                 })
#
#                 bundle.append('entries', {
#                     'batch_no': batch_no,
#                     'qty': item.qty
#                 })
#
#                 try:
#                     bundle.insert()
#                     frappe.msgprint(f'Serial and Batch Bundle created for Item Code: {item.item_code}', alert=True)
#
#                     # existing_bundle = frappe.get_doc('Serial and Batch Bundle', next_serial_number)
#                     # if not existing_bundle:
#                     #     frappe.throw(f'Serial and Batch Bundle {next_serial_number} not found.')
#
#                     # # Validate Bundle Creation
#                     # if not frappe.db.exists('Serial and Batch Bundle', next_serial_number):
#                     #     frappe.throw(f'Serial and Batch Bundle {next_serial_number} not found after creation.')
#
#                     # Map the created bundle number to the item code
#                     bundle_map[item.item_code] = next_serial_number
#
#                     # Update the Stock Entry items table
#                     for se_item in doc.items:
#                         if se_item.item_code == item.item_code:
#                             if hasattr(se_item, 'serial_and_batch_bundle'):
#                                 se_item.serial_and_batch_bundle = next_serial_number
#                             else:
#                                 frappe.throw(
#                                     f'Stock Entry does not have field `serial_and_batch_bundle` for Item Code: {item.item_code}'
#                                 )
#                     # doc.save()
#
#                     # if update_create_batch_bundles_info != 1:
#                     #     frappe.db.set_value("Stock Entry", doc.name, "update_create_batch_bundles_info", 1)
#
#                 except frappe.ValidationError as e:
#                     frappe.throw(f'Error creating Serial and Batch Bundle for Item Code: {item.item_code}. '
#                                  f'Please ensure all required fields are filled. Error details: {str(e)}')
#
#             else:
#                 frappe.throw(f'Warehouse is missing for item {item.item_code}')
#
#     return bundle_map



# ==========================================================


@frappe.whitelist(allow_guest=False)
def create_serial_and_batch_bundles(doc_name, method=None):
    doc = frappe.get_doc("Stock Entry", doc_name)
    bundle_map = {}



    if doc.stock_entry_type == 'Material Transfer for Manufacture':
        for item in doc.items:
            warehouse = item.get('s_warehouse')
            if warehouse:
                batch_no = get_fifo_batch_no(item.item_code)
                # next_serial_number = generate_next_serial_number()

                # generate one serial value and reuse it
                next_serial = generate_next_serial_number()

                bundle = frappe.get_doc({
                    'doctype': 'Serial and Batch Bundle',
                    'item_code': item.item_code,
                    'qty': item.qty,
                    # # 'name': next_serial_number,
                    # 'name': next_serial,
                    'status': 'Draft',
                    'type_of_transaction': 'Outward',
                    'voucher_type': 'Stock Entry',
                    'voucher_no': doc.name,
                    'item_name': item.item_name,
                    'warehouse': warehouse
                })

                bundle.append('entries', {
                    'batch_no': batch_no,
                    'qty': item.qty
                })

                try:
                    bundle.insert()
                    frappe.msgprint(f'Serial and Batch Bundle created for Item Code: {item.item_code}', alert=True)

                    exists_bundle = frappe.db.exists("Serial and Batch Bundle",
                                                     {"voucher_no": doc.name, "item_code": item.item_code})
                    if exists_bundle:

                        # Map the created bundle number to the item code
                        bundle_map[item.item_code] = bundle.name

                        # Update the Stock Entry items table
                        for se_item in doc.items:
                            if se_item.item_code == item.item_code:
                                if hasattr(se_item, 'serial_and_batch_bundle'):
                                    se_item.serial_and_batch_bundle = bundle.name
                                else:
                                    frappe.throw(
                                        f'Stock Entry does not have field `serial_and_batch_bundle` for Item Code: {item.item_code}'
                                    )

                        doc.save()

                        try:
                            if frappe.db.has_column("tabStock Entry", "update_create_batch_bundles_info"):
                                frappe.db.set_value("Stock Entry", doc.name, "update_create_batch_bundles_info", 1)
                        except Exception as e:
                            frappe.log_error(f"Failed to set update_create_batch_bundles_info on {doc.name}: {str(e)}",
                                             "create_serial_and_batch_bundles")

                        continue



                except frappe.ValidationError as e:
                    frappe.throw(f'Error creating Serial and Batch Bundle for Item Code: {item.item_code}. '
                                 f'Please ensure all required fields are filled. Error details: {str(e)}')

            else:
                frappe.throw(f'Warehouse is missing for item {item.item_code}')

    return bundle_map








def get_fifo_batch_no(item_code):
    batch_no = frappe.db.get_value('Batch',
                                   {'item': item_code},
                                   'name', order_by='creation asc')

    if not batch_no:
        frappe.throw(f'No available batch number for item {item_code}')
    return batch_no

# # ==============================================




def generate_next_serial_number():
    """Generate unique ID for Serial and Batch Bundle"""
    return str(uuid.uuid4().hex)[:16]




# -----------------------------------
# def generate_next_serial_number():
#     last_bundle = frappe.get_all('Serial and Batch Bundle', fields=['name'],
#                                  order_by='name desc', limit=1)
#     if last_bundle:
#         last_serial = last_bundle[0]['name']
#         return increment_serial_number(last_serial)
#     else:
#         return 'SABB-00000001'
#
#
# def increment_serial_number(serial_number):
#     prefix = 'SABB-'
#     number_part = int(serial_number.replace(prefix, ''), 10)
#     next_number = number_part + 1
#     return prefix + str(next_number).zfill(8)
# # ==============================================




# def generate_next_serial_number():
#     last_bundle = frappe.get_all(
#         'Serial and Batch Bundle',
#         filters=[['name', 'like', 'SABB-%']],
#         fields=['name'],
#         order_by='name desc',
#         limit=1
#     )
#     if last_bundle:
#         last_serial = last_bundle[0]['name']
#         return increment_serial_number(last_serial)
#     else:
#         return 'SABB-00000001'
#
#
# def increment_serial_number(serial_number):
#     prefix = 'SABB-'
#     if not serial_number.startswith(prefix):
#         m = re.search(r'(\d{1,})$', serial_number)
#         if m:
#             number_part = int(m.group(1))
#         else:
#             number_part = 0
#     else:
#         numeric_part = serial_number[len(prefix):]
#         m = re.search(r'(\d+)', numeric_part)
#         if m:
#             number_part = int(m.group(1))
#         else:
#             number_part = 0
#
#     next_number = number_part + 1
#     return prefix + str(next_number).zfill(8)




# ==============================================

# def generate_next_serial_number():
#     last_bundle = frappe.get_all('Serial and Batch Bundle', fields=['name'],
#                                  order_by='name desc', limit=1)
#     if last_bundle:
#         last_serial = last_bundle[0]['name']
#         return increment_serial_number(last_serial)
#     else:
#         return 'SABB-00000001'
#
#
# def increment_serial_number(serial_number):
#     prefix = 'SABB-'
#     number_part = int(serial_number.replace(prefix, ''), 10)
#     next_number = number_part + 1
#     return prefix + str(next_number).zfill(8)


# ==============================================

# # ==============================================
# # ==============================================
#
# def generate_next_serial_number():
#     """
#     Get the last created Serial and Batch Bundle name
#     and return an incremented serial using increment_serial_number().
#     If there is no existing record, return a sensible starting name.
#     """
#     last = frappe.db.sql("""
#         SELECT name
#         FROM `tabSerial and Batch Bundle`
#         ORDER BY name DESC
#         LIMIT 1
#     """, as_dict=1)
#
#     if last and last[0].get("name"):
#         last_name = last[0]["name"]
#         return increment_serial_number(last_name)
#     else:
#         return "SABB-0001"
#
#
# def increment_serial_number(serial_number: str) -> str:
#     """
#     Increment a serial number
#     """
#     if not serial_number:
#         return "SABB-0001"
#
#     m = re.search(r'(\d+)$', serial_number)
#     if m:
#         num_str = m.group(1)
#         prefix = serial_number[:-len(num_str)]
#         try:
#             num = int(num_str, 10) + 1
#         except ValueError:
#             return f"{serial_number}-0001"
#         width = len(num_str)
#         return f"{prefix}{num:0{width}d}"
#     else:
#         return f"{serial_number}-0001"
#
# # ==============================================
# # ==============================================




# ======== END create_serial_and_batch_bundles  ========








# ===========================================================
# ===========================================================






# ========================================================================
# ========================================================================
# ========  Update the qty of a specific Stock Entry Detail row  ========


# @frappe.whitelist()
# def update_stock_entry_detail(docname, item_code, new_qty):
#     """
#     Update the qty of a specific Stock Entry Detail row.
#
#     Args:
#         docname (str): The name of the Stock Entry document.
#         item_code (str): The item code to update.
#         new_qty (float): The new quantity to set.
#     """
#     stock_entry = frappe.get_doc("Stock Entry", docname)
#
#     try:
#         frappe.db.sql("""
#                 UPDATE `tabStock Entry Detail`
#                 SET qty = %s, transfer_qty = %s
#                 WHERE parent = %s AND item_code = %s
#             """, (new_qty, new_qty, docname, item_code), as_dict=False)
#
#         frappe.db.commit()
#         return _("Quantity updated successfully")
#     except Exception as e:
#         frappe.db.rollback()
#         frappe.throw(_("Error updating quantities: {0}").format(str(e)))




@frappe.whitelist()
def update_stock_entry_detail(docname, item_code, idx, new_qty):
    """
    Update the qty of a specific Stock Entry Detail row.

    Args:
        docname (str): The name of the Stock Entry document.
        item_code (str): The item code to update.
        idx (int): The idx of the item to update.
        new_qty (float): The new quantity to set.
    """
    try:
        frappe.db.sql("""
                    UPDATE `tabStock Entry Detail`
                    SET qty = %s, transfer_qty = %s, change_qty_a_010 = %s
                    WHERE parent = %s AND item_code = %s AND idx = %s
                """, (new_qty, new_qty, 1, docname, item_code, idx), as_dict=False)

        frappe.db.commit()

        # frappe.db.set_value("Stock Entry Detail", docname, "change_qty_a_010", 1)
        # return _("Quantity updated successfully")
    except Exception as e:
        frappe.db.rollback()
        frappe.throw(_("Error updating quantities: {0}").format(str(e)))





# ========================================================================
# ========================================================================






# ========================================================================
# ========================================================================
# ========= Update the qty of a specific Stock Entry Detail row and transfer_qty ===========



@frappe.whitelist()
def update_qty_stock_entry_detail_from_transfer_qty(docname):
    """
    Update the qty of Stock Entry Detail rows where is_finished_item is 1 based on transfer_qty.

    Args:
        docname (str): The name of the Stock Entry document.
    """
    try:
        # Fetch the Stock Entry Detail rows with is_finished_item = 1
        details = frappe.get_all(
            "Stock Entry Detail",
            filters={"parent": docname, "is_finished_item": 1},
            fields=["name", "transfer_qty"]
        )

        if not details:
            frappe.msgprint(
                _("No matching Stock Entry Detail found or is_finished_item is not 1."),
                indicator='red',
                alert=True
            )
            return

        for detail in details:
            # Update qty field to be the same as transfer_qty
            frappe.db.sql("""
                UPDATE `tabStock Entry Detail`
                SET qty = %s
                WHERE name = %s
            """, (detail.transfer_qty, detail.name))

        frappe.db.commit()
        # frappe.msgprint(_("Quantities updated successfully"))

    except Exception as e:
        frappe.db.rollback()
        frappe.throw(_("Error updating quantities: {0}").format(str(e)))






# @frappe.whitelist()
# def update_qty_stock_entry_detail_from_transfer_qty(docname):
#     """
#     Update the qty, basic_rate, valuation_rate, basic_amount, and amount of Stock Entry Detail rows
#     where is_finished_item is 1 based on transfer_qty and standard_valuation_rate.
#
#     Args:
#         docname (str): The name of the Stock Entry document.
#     """
#     try:
#         # Fetch the Stock Entry Detail rows with is_finished_item = 1
#         details = frappe.get_all(
#             "Stock Entry Detail",
#             filters={"parent": docname, "is_finished_item": 1},
#             fields=["name", "transfer_qty", "standard_valuation_rate", "qty",
#                     "basic_rate", "valuation_rate", "basic_amount", "amount"]
#         )
#
#         if not details:
#             frappe.msgprint(
#                 _("No matching Stock Entry Detail found or is_finished_item is not 1."),
#                 indicator='red',
#                 alert=True
#             )
#             return
#
#         for detail in details:
#             # Calculate the basic_rate and valuation_rate
#             standard_valuation_rate = detail.standard_valuation_rate
#             basic_rate = detail.basic_rate
#             valuation_rate = detail.valuation_rate
#
#             # # Calculate the basic_amount and amount
#             # basic_amount = standard_valuation_rate * detail.qty
#             basic_amount = standard_valuation_rate * detail.transfer_qty
#             amount = standard_valuation_rate * detail.transfer_qty
#
#             # # Update the fields in the database
#             # frappe.db.sql("""
#             #     UPDATE `tabStock Entry Detail`
#             #     SET qty = %s,
#             #         basic_rate = %s,
#             #         valuation_rate = %s,
#             #         basic_amount = %s,
#             #         amount = %s
#             #     WHERE name = %s
#             # """, (detail.transfer_qty, basic_rate, valuation_rate, basic_amount, amount, detail.name))
#
#             # Update the fields in the database
#             frappe.db.sql("""
#                             UPDATE `tabStock Entry Detail`
#                             SET qty = %s,
#                                 basic_rate = %s,
#                                 valuation_rate = %s,
#                                 basic_amount = %s,
#                                 amount = %s
#                             WHERE name = %s
#                         """, (detail.transfer_qty, basic_amount, basic_amount, basic_amount, amount, detail.name))
#
#         # for detail in details:
#         #     # frappe.msgprint(str(detail.transfer_qty))
#         #     # frappe.msgprint(str(detail.name))
#         #
#         #     # Update the fields in the database
#         #     frappe.db.sql("""
#         #                 UPDATE `tabStock Entry Detail`
#         #                 SET qty = %s
#         #                 WHERE name = %s
#         #             """, (detail.transfer_qty, detail.name))
#
#         frappe.db.commit()
#         # frappe.msgprint(_("Quantities and rates updated successfully"))
#
#     except Exception as e:
#         frappe.db.rollback()
#         frappe.throw(_("Error updating quantities and rates: {0}").format(str(e)))






# # ============= ** { Change Raw Material Cost } ** ===============
#
#
# @frappe.whitelist()
# def update_qty_stock_entry_detail_from_transfer_qty(docname):
#     """
#     Update the qty, basic_rate, valuation_rate, basic_amount, and amount of Stock Entry Detail rows
#     where is_finished_item is 1 based on transfer_qty and standard_valuation_rate.
#     Also recalculate total_outgoing_value, total_incoming_value, and value_difference.
#
#     Args:
#         docname (str): The name of the Stock Entry document.
#     """
#     try:
#         # Fetch the Stock Entry Detail rows with is_finished_item = 1
#         details = frappe.get_all(
#             "Stock Entry Detail",
#             filters={"parent": docname, "is_finished_item": 1},
#             fields=["name", "transfer_qty", "standard_valuation_rate", "qty",
#                     "basic_rate", "valuation_rate", "basic_amount", "amount"]
#         )
#
#         if not details:
#             frappe.msgprint(
#                 _("No matching Stock Entry Detail found or is_finished_item is not 1."),
#                 indicator='red',
#                 alert=True
#             )
#             return
#
#         total_incoming_value_is_finished_item = 0
#         total_incoming_value_is_scrap_item = 0
#
#         for detail in details:
#             standard_valuation_rate = detail.standard_valuation_rate
#             basic_rate_a = detail.basic_rate
#             valuation_rate = detail.valuation_rate
#             transfer_qty_a = detail.transfer_qty
#
#             basic_amount_a = standard_valuation_rate * detail.transfer_qty
#             amount_a = standard_valuation_rate * detail.transfer_qty
#
#
#             frappe.db.sql("""
#                 UPDATE `tabStock Entry Detail`
#                 SET qty = %s,
#                     basic_rate = %s,
#                     valuation_rate = %s,
#                     basic_amount = %s,
#                     amount = %s
#                 WHERE name = %s
#             """, (detail.transfer_qty, basic_amount_a, basic_amount_a, basic_amount_a, amount_a, detail.name))
#
#             frappe.db.commit()
#
#             # if detail.transfer_qty > 0:
#             #     total_incoming_value += amount
#             # else:
#             #     pass
#
#             amount_aa = amount_a * transfer_qty_a
#
#             total_incoming_value_is_finished_item += amount_aa
#
#
#         details_scrap = frappe.get_all(
#             "Stock Entry Detail",
#             filters={"parent": docname, "is_scrap_item": 1},
#             fields=["name", "transfer_qty", "standard_valuation_rate", "qty",
#                     "basic_rate", "valuation_rate", "basic_amount", "amount"]
#         )
#
#         for detail_b in details_scrap:
#             standard_valuation_rate = detail_b.standard_valuation_rate
#             total_qty = detail_b.qty
#             basic_rate_b = detail_b.basic_rate
#
#             basic_amount_b = standard_valuation_rate * detail_b.qty
#
#             amount_b = basic_rate_b * total_qty
#
#             total_incoming_value_is_scrap_item += amount_b
#
#         # Calculate total incoming value
#         total_incoming_value = total_incoming_value_is_finished_item + total_incoming_value_is_scrap_item
#
#         # # frappe.msgprint(str(total_incoming_value_is_finished_item))
#         # # frappe.msgprint(str(total_incoming_value_is_scrap_item))
#         # # frappe.msgprint(str(total_incoming_value))
#         #
#         # frappe.db.sql("""
#         #     UPDATE `tabStock Entry`
#         #     SET total_incoming_value = %s
#         #     WHERE name = %s
#         # """, (total_incoming_value, docname))
#
#         # Fetch current total_outgoing_value from tabStock Entry
#         total_outgoing_value = frappe.db.get_value(
#             "Stock Entry",
#             {"name": docname},
#             "total_outgoing_value"
#         ) or 0.0
#
#         # Calculate value_difference
#         value_difference = total_incoming_value - total_outgoing_value
#
#         # Update total_incoming_value and value_difference in Stock Entry
#         frappe.db.sql("""
#                     UPDATE `tabStock Entry`
#                     SET total_incoming_value = %s,
#                         value_difference = %s
#                     WHERE name = %s
#                 """, (total_incoming_value, value_difference, docname))
#
#         frappe.db.commit()
#         # frappe.msgprint(_("Quantities and rates updated successfully"))
#
#         # Fetch the Stock Entry
#         stock_entry = frappe.get_doc("Stock Entry", docname)
#         bom_no = stock_entry.bom_no
#
#         if not bom_no:
#             frappe.throw(_("No BOM linked to this Stock Entry."))
#
#         bom_item_detail = frappe.get_all(
#             "BOM Item",
#             filters={"parent": bom_no, },
#             fields=["item_code", "rate"],
#         )
#
#         bom_item_item_code = bom_item_detail[0].get('item_code')
#         bom_item_rate = bom_item_detail[0].get('rate')
#
#         frappe.db.sql("""
#                     UPDATE `tabStock Entry Detail`
#                     SET basic_rate = %s, valuation_rate = %s
#                     WHERE parent = %s AND item_code = %s
#                 """, (bom_item_rate, bom_item_rate, docname, bom_item_item_code))
#
#         frappe.db.commit()
#
#         # Execute the SQL update
#         frappe.db.sql("""
#             UPDATE `tabStock Entry Detail`
#             SET
#                 basic_rate = %s,
#                 valuation_rate = %s,
#                 basic_amount = qty * %s,
#                 amount = qty * %s
#             WHERE parent = %s AND item_code = %s
#         """, (
#             flt(bom_item_rate), flt(bom_item_rate), flt(bom_item_rate), flt(bom_item_rate), docname,
#             bom_item_item_code))
#
#         frappe.db.commit()
#
#         frappe.msgprint(" __ Valuation Rate updated successfully!", alert=True)
#
#
#
#     except Exception as e:
#         frappe.db.rollback()
#         frappe.throw(_("Error updating quantities and rates: {0}").format(str(e)))
#
# # ============= ** { Change Raw Material Cost } ** ===============







# ========================================================================
# ========================================================================









# ========================================================================
# ========================================================================
# ========= Fetch Qty (Finished Item) & UOM (ربطة) ===========








@frappe.whitelist()
def update_finished_item_qty_uom(doc, method=None):
    """
    Updates the Stock Entry items by splitting items into separate rows if:
    - is_finished_item is true
    - UOM is "ربطة"
    - qty > 1
    """

    doc = frappe.get_doc('Stock Entry', doc)

    stock_entry_items = frappe.get_all(
        "Stock Entry Detail",
        filters={"parent": doc.name},
        fields=["name", "item_code", "qty", "uom", "is_finished_item", "is_scrap_item", "basic_rate", "bom_no", "item_name",
                "standard_deviation_a_020", "t_warehouse"]
    )

    # ======== START Fetch total_cost From BOM ==============
    if isinstance(doc, str):
        stock_entry = frappe.get_doc("Stock Entry", doc)
    else:
        stock_entry = doc

    bom_no = stock_entry.bom_no

    bom_fetch_total_cost = frappe.get_all(
        "BOM",
        filters={"name": bom_no},
        fields=["total_cost"]
    )

    if not bom_fetch_total_cost:
        frappe.throw(_("BOM Total Cost not found."))

    bom_total_cost = bom_fetch_total_cost[0].get('total_cost')

    # ======== END Fetch total_cost From BOM ==============

    try:
        for item in stock_entry_items:
            if item["is_finished_item"] == 1 and item["uom"] == "ربطة" and item["qty"] > 1:
                total_qty = item["qty"]

                # Get the whole part and the decimal part
                whole_qty = int(total_qty)
                decimal_qty = round(total_qty - whole_qty, 2)

                # # Update the original item to have quantity 1
                # frappe.db.set_value("Stock Entry Detail", item["name"], "qty", 1)

                # Update the original item
                frappe.db.set_value("Stock Entry Detail", item["name"], {
                    "qty": 1,
                    "basic_rate": bom_total_cost,
                    "valuation_rate": bom_total_cost,
                    "basic_amount": bom_total_cost,
                    "amount": bom_total_cost,
                })


                # Insert rows for the whole quantity
                for i in range(1, whole_qty):
                    query = """
                            INSERT INTO `tabStock Entry Detail`
                            (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_finished_item, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                            SELECT
                                IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                %(parent)s,
                                %(item_code)s,
                                CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                %(qty)s,
                                %(basic_rate)s,
                                %(valuation_rate)s,
                                %(basic_amount)s,
                                %(amount)s,
                                %(uom)s,
                                %(stock_uom)s,
                                'Stock Entry',
                                'items',
                                0,
                                1,
                                %(bom_no)s,
                                1,
                                %(item_name)s,
                                %(standard_deviation_a_020)s,
                                %(t_warehouse)s
                            FROM
                                `tabStock Entry Detail`
                            WHERE parent = %(parent)s;
                            """
                    params = {
                        "parent": doc.name,
                        "item_code": item["item_code"],
                        "qty": 1,
                        "basic_rate": bom_total_cost,
                        "valuation_rate": bom_total_cost,
                        "basic_amount": bom_total_cost,
                        "amount": bom_total_cost,
                        "uom": item["uom"],
                        "stock_uom": item["uom"],
                        "bom_no": item["bom_no"],
                        "item_name": item["item_name"],
                        "standard_deviation_a_020": item["standard_deviation_a_020"],
                        "t_warehouse": item["t_warehouse"]
                    }
                    frappe.db.sql(query, params)

                # Insert row for the decimal quantity if it exists
                if decimal_qty > 0:
                    query = """
                            INSERT INTO `tabStock Entry Detail`
                            (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_finished_item, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                            SELECT
                                IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                %(parent)s,
                                %(item_code)s,
                                CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                %(qty)s,
                                %(basic_rate)s,
                                %(valuation_rate)s,
                                %(basic_amount)s,
                                %(amount)s,
                                %(uom)s,
                                %(stock_uom)s,
                                'Stock Entry',
                                'items',
                                0,
                                1,
                                %(bom_no)s,
                                1,
                                %(item_name)s,
                                %(standard_deviation_a_020)s,
                                %(t_warehouse)s
                            FROM
                                `tabStock Entry Detail`
                            WHERE parent = %(parent)s;
                            """
                    params = {
                        "parent": doc.name,
                        "item_code": item["item_code"],
                        "qty": decimal_qty,
                        "basic_rate": bom_total_cost,
                        "valuation_rate": bom_total_cost,
                        "basic_amount": bom_total_cost * decimal_qty,
                        "amount": bom_total_cost * decimal_qty,
                        "uom": item["uom"],
                        "stock_uom": item["uom"],
                        "bom_no": item["bom_no"],
                        "item_name": item["item_name"],
                        "standard_deviation_a_020": item["standard_deviation_a_020"],
                        "t_warehouse": item["t_warehouse"]
                    }
                    frappe.db.sql(query, params)

        frappe.db.commit()
        frappe.msgprint(_("Stock Entry items updated successfully."), alert=True)
        doc.reload()

        frappe.db.set_value("Stock Entry", doc, "update_valuation_rate_a_010", 1)

    except Exception as e:
        frappe.throw(_("An error occurred: {0}").format(str(e)))





# ========================================================================
# ========================================================================







# ========================================================================
# ========================================================================
# ========= Set the scrap_material_cost and base_scrap_material_cost to 0 ===========




# @frappe.whitelist()
# def update_bom_cost(doc, method=None):
#     frappe.db.sql("""
#         UPDATE `tabBOM`
#         SET scrap_material_cost = 0, base_scrap_material_cost = 0
#         WHERE name = %s
#     """, (doc,))
#
#     frappe.db.commit()
#
#     bom_doc = frappe.get_doc('BOM', doc)
#     return bom_doc







# ========================================================================
# ========================================================================









# ========================================================================
# ========================================================================
# ========  Update the Cost (Valuation Rate) ========


# @frappe.whitelist()
# def update_stock_entry_valuation_rate(docname, item_code):
#     """
#     Update the Cost (Valuation Rate)
#
#     Args:
#         docname (str): The name of the Stock Entry document.
#         item_code (str): The item code to update.
#     """
#     try:
#         # stock_entry = frappe.get_doc("Stock Entry", docname)
#         # bom_no = stock_entry.bom_no
#         bom_no = docname.bom_no
#
#         bom_item_detail = frappe.get_all(
#             "BOM Item",
#             filters={"parent": bom_no},
#             fields=["item_code", "rate"],
#         )
#
#         bom_item_code = bom_item_detail[0].get('item_code')
#         bom_item_rate = bom_item_detail[0].get('rate')
#
#
#         frappe.db.sql("""
#                     UPDATE `tabStock Entry Detail`
#                     SET basic_rate = %s, valuation_rate = %s
#                     WHERE parent = %s AND item_code = %s
#                 """, (bom_item_rate, bom_item_rate, docname, item_code), as_dict=False)
#
#         frappe.db.commit()
#
#     except Exception as e:
#         frappe.db.rollback()
#         frappe.throw(_("Error updating cost: {0}").format(str(e)))




# # # ============= ** { Change Raw Material Cost } ** ===============
# @frappe.whitelist()
# def update_stock_entry_valuation_rate(docname, item_code):
#     """
#     Update the Cost (Valuation Rate) for a specific item in a Stock Entry.
#
#     Args:
#         docname (str): The name of the Stock Entry document.
#         item_code (str): The item code to update.
#     """
#     try:
#         stock_entry = frappe.get_doc("Stock Entry", docname)
#         bom_no = stock_entry.bom_no
#
#         bom_item_detail = frappe.get_all(
#             "BOM Item",
#             filters={"parent": bom_no, "item_code": item_code},
#             fields=["rate"],
#             limit=1
#         )
#
#         if not bom_item_detail:
#             frappe.throw(_("BOM Item with item code {0} not found.").format(item_code))
#
#         bom_item_rate = bom_item_detail[0].get('rate')
#
#         frappe.db.sql("""
#             UPDATE `tabStock Entry Detail`
#             SET basic_rate = %s, valuation_rate = %s
#             WHERE parent = %s AND item_code = %s
#         """, (bom_item_rate, bom_item_rate, docname, item_code))
#
#         frappe.db.commit()
#
#         # # stock_entry.set_work_order_details()
#         # # stock_entry.set_transfer_qty()
#         # # stock_entry.set_actual_qty()
#         # stock_entry.calculate_rate_and_amount()
#         # stock_entry.save()
#
#
#         # # Fetch the Stock Entry Detail document and calculate basic_amount
#         # stock_entry_detail = frappe.get_doc("Stock Entry Detail", {"parent": docname, "item_code": item_code})
#         #
#         # # Calculate and update the basic_amount
#         # stock_entry_detail.basic_rate = flt(bom_item_rate)
#         # stock_entry_detail.basic_amount = flt(stock_entry_detail.qty) * flt(bom_item_rate)
#         # stock_entry_detail.amount = flt(stock_entry_detail.qty) * flt(bom_item_rate)
#         #
#         # stock_entry_detail.save()
#
#         frappe.db.sql("""
#             UPDATE `tabStock Entry Detail`
#             SET
#                 basic_rate = %s,
#                 basic_amount = qty * %s,
#                 amount = qty * %s
#             WHERE parent = %s AND item_code = %s
#         """, (flt(bom_item_rate), flt(bom_item_rate), flt(bom_item_rate), docname, item_code))
#
#         frappe.db.commit()
#
#         # # Recalculate total incoming and outgoing values
#         # stock_entry.set_total_incoming_outgoing_value()
#         # stock_entry.save()
#
#         # # `stock_entry`
#         # stock_entry.set_total_incoming_outgoing_value()
#         # stock_entry.save(ignore_permissions=True)
#
#         # # Retrieve the Stock Entry document
#         # stock_entry = frappe.get_doc('Stock Entry', docname)
#         #
#         # if not isinstance(stock_entry, frappe.model.document.Document):
#         #     raise ValueError("The retrieved stock_entry is not a valid document.")
#         #
#         # stock_entry.set_total_incoming_outgoing_value()
#         # stock_entry.save(ignore_permissions=True)
#
#
#     except Exception as e:
#         frappe.db.rollback()
#         frappe.throw(_("Error updating cost for item code {0}: {1}").format(item_code, str(e)))
#
# # # ============= ** { Change Raw Material Cost } ** ===============






# ========================================================================
# ========================================================================








# ========================================================================
# ========================================================================
# =======  START Calc Valuation Rate IN Material Transfer for Manufacture  ========





@frappe.whitelist(allow_guest=True)
def update_valuation_rate_in_material_transfer_for_manufacture(doc, item_code, method=None):
    """
    Updates Calc Valuation Rate IN Material Transfer for Manufacture

    Args:
        doc (Document): The Stock Entry document.
    """

    if isinstance(doc, str):
        stock_entry = frappe.get_doc("Stock Entry", doc)
    else:
        stock_entry = doc

    # Check if the Stock Entry type is 'Material Transfer for Manufacture'
    if stock_entry.stock_entry_type != "Material Transfer for Manufacture":
        # frappe.msgprint("This script only works for 'Material Transfer for Manufacture' type Stock Entries.", alert=True)
        return

    try:

        frappe.msgprint("START This script 'Material Transfer for Manufacture' ", alert=True)

        bom_no = stock_entry.bom_no

        bom_item_detail = frappe.get_all(
            "BOM Item",
            filters={"parent": bom_no, "item_code": item_code},
            fields=["rate"],
            limit=1
        )

        if not bom_item_detail:
            frappe.throw(_("BOM Item with item code {0} not found.").format(item_code))

        bom_item_rate = bom_item_detail[0].get('rate')

        # stock_entry.calculate_rate_and_amount()

        frappe.db.sql("""
            UPDATE `tabStock Entry Detail`
            SET basic_rate = %s, valuation_rate = %s, basic_amount = qty * %s, amount = qty * %s
            WHERE parent = %s AND item_code = %s
        """, (bom_item_rate, bom_item_rate, bom_item_rate, bom_item_rate, stock_entry.name,
              item_code))

        frappe.db.commit()

        # frappe.msgprint(str(bom_item_rate), alert=True)

        # stock_entry.set_work_order_details()
        # stock_entry.set_transfer_qty()
        # stock_entry.set_actual_qty()
        # stock_entry.calculate_rate_and_amount()
        # stock_entry.save(ignore_permissions=True)

        # stock_entry.set_total_incoming_outgoing_value()
        # stock_entry.set_total_amount()

        # # stock_entry.calculate_rate_and_amount()
        # stock_entry.save(ignore_permissions=True)




        frappe.msgprint("END This script 'Material Transfer for Manufacture' ", alert=True)
    except Exception as e:
        frappe.throw(_("Error Updating Valuation Rate for Item Code {0}: {1}").format(item_code, str(e)))







    # # ======== START IF Condition Check  =============
    # # if doc.bom_check == 1:
    #
    # bom_check_detail = frappe.get_all(
    #     "Stock Entry",
    #     filters={"name": doc.name},
    #     fields=["bom_check",],
    # )
    # bom_check_info = bom_check_detail[0].get('bom_check')








# =======  END Calc Valuation Rate IN Material Transfer for Manufacture  ========
# ========================================================================
# ========================================================================








# ========================================================================
# ========================================================================
# =======  START  Custom override for get_items_for_mr (Production Plan)  ========



# @frappe.whitelist(allow_guest=True)
# def get_items_for_material_requests_a(doc, warehouses=None, method=None):
#     """
#     Production Plan
#
#     Args:
#         doc (Document): The Production Plan document.
#     """
#     if isinstance(doc, str):
#         production_plan = frappe.get_doc("Production Plan", doc)
#     else:
#         production_plan = doc
#     if warehouses:
#         frappe.msgprint(str(warehouses))
#
#     return warehouses









# # -------------------------------------------
# @frappe.whitelist(allow_guest=True)
# def get_items_for_material_requests_a(doc, warehouses=None, method=None):
#     """
#     Fetch items for the material request in a Production Plan and add them to the `mr_items` table.
#
#     Args:
#         doc (Document or str): The Production Plan document.
#         warehouses (list): List of warehouses (optional).
#         method (str, optional): Optional method argument.
#     """
#
#     if isinstance(doc, str):
#         production_plan = frappe.get_doc("Production Plan", doc)
#     else:
#         production_plan = doc
#
#     if not production_plan:
#         frappe.throw(_("Invalid Production Plan Document"))
#
#     # Clear existing mr_items
#     production_plan.set("mr_items", [])
#
#     po_items = production_plan.get("po_items") if production_plan.get("po_items") else production_plan.get("items")
#
#     if not po_items or not any(row.get("item_code") for row in po_items):
#         frappe.throw(_("Items to Manufacture are required to pull the Raw Materials."), title=_("Items Required"))
#
#     mr_items = []
#
#     for data in po_items:
#         item_code = data.get("item_code")
#         if not item_code:
#             continue
#
#         planned_qty = data.get("required_qty") or data.get("planned_qty")
#         warehouse = production_plan.get("for_warehouse") or data.get("warehouse")
#
#         if not planned_qty:
#             frappe.throw(_("For item {0}: Enter Planned Qty").format(item_code))
#
#         mr_item = frappe._dict({
#             "item_code": item_code,
#             "warehouse": warehouse,
#             "item_name": data.get("item_name"),
#             "quantity": planned_qty,
#             "uom": data.get("uom"),
#             "description": data.get("description"),
#             "schedule_date": data.get("schedule_date"),
#             "material_request_type": data.get("material_request_type") or "Purchase",
#             "conversion_factor": data.get("conversion_factor") or 1.0,
#             "min_order_qty": data.get("min_order_qty") or 1,
#             "requested_qty": data.get("requested_qty") or 0,
#             "projected_qty": data.get("projected_qty") or 0,
#             "actual_qty": data.get("actual_qty") or 0,
#             "reserved_qty_for_production": data.get("reserved_qty_for_production") or 0,
#             "ordered_qty": data.get("ordered_qty") or 0,
#             "safety_stock": data.get("safety_stock") or 0,
#         })
#
#         mr_items.append(mr_item)
#
#     if warehouses:
#         mr_items = [item for item in mr_items if item.get("warehouse") in warehouses]
#
#     for mr_item in mr_items:
#         production_plan.append("mr_items", mr_item)
#
#     production_plan.save()
#
#     # frappe.msgprint(f"{len(mr_items)} items added to the Material Request.")
#
#     return production_plan.mr_items
# # -------------------------------------------












#
# # # -------------------------------------------
# @frappe.whitelist(allow_guest=True)
# def get_items_for_material_requests_a(doc, warehouses=None, method=None):
#     """
#     Fetch raw materials from BOM for the material request in a Production Plan
#     and add them to the `mr_items` table.
#
#     Args:
#         doc (Document or str): The Production Plan document.
#         warehouses (list): List of warehouses (optional).
#         method (str, optional): Optional method argument.
#     """
#
#     if isinstance(doc, str):
#         production_plan = frappe.get_doc("Production Plan", doc)
#     else:
#         production_plan = doc
#
#     if not production_plan:
#         frappe.throw(_("Invalid Production Plan Document"))
#
#     # Clear existing mr_items
#     production_plan.set("mr_items", [])
#
#     mr_items = []
#
#     po_items = production_plan.get("po_items") if production_plan.get("po_items") else production_plan.get("items")
#
#     if not po_items or not any(row.get("item_code") for row in po_items):
#         frappe.throw(_("Items to Manufacture are required to pull the Raw Materials."), title=_("Items Required"))
#
#     for data in po_items:
#         item_code = data.get("item_code")
#         planned_qty = data.get("planned_qty")
#         if not item_code:
#             continue
#
#         bom_name = frappe.db.get_value("BOM", {"item": item_code, "is_active": 1, "is_default": 1}, "name")
#         if not bom_name:
#             frappe.throw(_("No active BOM found for item {0}").format(item_code))
#
#         bom_doc = frappe.get_doc("BOM", bom_name)
#
#         bom_item_detail = frappe.get_all(
#             "BOM Item",
#             filters={"parent": bom_name},
#             fields=["item_code", "item_name", "qty", "uom", "description", "conversion_factor"],
#         )
#
#         frappe.msgprint(str(po_items))
#         frappe.msgprint("=================")
#         frappe.msgprint(str(item_code))
#         frappe.msgprint("=================")
#         frappe.msgprint(str(bom_name))
#         frappe.msgprint("=================")
#         frappe.msgprint(str(bom_doc))
#         frappe.msgprint("=================")
#         frappe.msgprint(str(bom_item_detail))
#         frappe.msgprint("=================")
#
#         for bom_item in bom_item_detail:
#             raw_material_code = bom_item["item_code"]
#             raw_material_qty = bom_item["qty"]
#             warehouse = production_plan.get("for_warehouse") or data.get("warehouse")
#
#             frappe.msgprint("-------------")
#             frappe.msgprint("-------------")
#             frappe.msgprint(str(bom_item_detail))
#             frappe.msgprint("-------------")
#             frappe.msgprint(str(raw_material_code))
#             frappe.msgprint(str(raw_material_qty))
#             frappe.msgprint(str(warehouse))
#             frappe.msgprint("-------------")
#
#             mr_item = frappe._dict({
#                 "item_code": raw_material_code,
#                 "warehouse": warehouse,
#                 "item_name": bom_item["item_name"],
#                 # "quantity": raw_material_qty * (data.get("required_qty") or 1),
#                 "quantity": raw_material_qty * (data.get("planned_qty") or 1),
#                 "uom": bom_item["uom"],
#                 "description": bom_item["description"],
#                 "schedule_date": data.get("schedule_date"),
#                 "material_request_type": data.get("material_request_type") or "Purchase",
#                 "conversion_factor": bom_item["conversion_factor"] or 1.0,
#                 # "min_order_qty": bom_item["min_order_qty"] or 1,
#                 "requested_qty": 0,
#                 "projected_qty": 0,
#                 "actual_qty": 0,
#                 "reserved_qty_for_production": 0,
#                 "ordered_qty": 0,
#                 "safety_stock": 0,
#             })
#
#             mr_items.append(mr_item)
#
#             frappe.msgprint("*****************")
#             frappe.msgprint(str(mr_items))
#             frappe.msgprint("*****************")
#
#     if warehouses:
#         mr_items = [item for item in mr_items if item.get("warehouse") in warehouses]
#
#     for mr_item in mr_items:
#         production_plan.append("mr_items", mr_item)
#
#     production_plan.save()
#
#     return production_plan.mr_items
# # # -------------------------------------------













# # # -------------------------------------------
# # # -------------------------------------------
#
# @frappe.whitelist(allow_guest=True)
# def get_items_for_material_requests_a(doc, warehouses=None, method=None):
#     """
#     Fetch raw materials from BOM for the material request in a Production Plan
#     and add them to the `mr_items` table.
#
#     Args:
#         doc (Document or str): The Production Plan document.
#         warehouses (list): List of warehouses (optional).
#         method (str, optional): Optional method argument.
#     """
#
#     if isinstance(doc, str):
#         production_plan = frappe.get_doc("Production Plan", doc)
#     else:
#         production_plan = doc
#
#     if not production_plan:
#         frappe.throw(_("Invalid Production Plan Document"))
#
#     # Clear existing mr_items
#     production_plan.set("mr_items", [])
#
#     mr_items = []
#
#     po_items = production_plan.get("po_items") if production_plan.get("po_items") else production_plan.get("items")
#
#     if not po_items or not any(row.get("item_code") for row in po_items):
#         frappe.throw(_("Items to Manufacture are required to pull the Raw Materials."), title=_("Items Required"))
#
#     for data in po_items:
#         item_code = data.get("item_code")
#         planned_qty = data.get("planned_qty")
#         if not item_code:
#             continue
#
#         bom_name = frappe.db.get_value("BOM", {"item": item_code, "is_active": 1, "is_default": 1}, "name")
#         if not bom_name:
#             frappe.throw(_("No active BOM found for item {0}").format(item_code))
#
#         bom_doc = frappe.get_doc("BOM", bom_name)
#
#         bom_item_detail = frappe.get_all(
#             "BOM Item",
#             filters={"parent": bom_name},
#             fields=["item_code", "item_name", "qty", "uom", "description", "conversion_factor"],
#         )
#
#         for bom_item in bom_item_detail:
#             raw_material_code = bom_item["item_code"]
#             raw_material_qty = bom_item["qty"]
#             warehouse = production_plan.get("for_warehouse") or data.get("warehouse")
#
#             acute_qty = frappe.db.sql("""
#                 SELECT SUM(actual_qty) AS acute_qty
#                 FROM `tabBin`
#                 WHERE item_code = %s
#             """, raw_material_code, as_dict=True)
#
#             acute_qty = acute_qty[0].get("acute_qty", 0) if acute_qty else 0
#
#             mr_item = frappe._dict({
#                 "item_code": raw_material_code,
#                 "warehouse": warehouse,
#                 "item_name": bom_item["item_name"],
#                 "quantity": raw_material_qty * (data.get("planned_qty") or 1),
#                 "uom": bom_item["uom"],
#                 "description": bom_item["description"],
#                 "schedule_date": data.get("schedule_date"),
#                 "material_request_type": data.get("material_request_type") or "Purchase",
#                 "conversion_factor": bom_item["conversion_factor"] or 1.0,
#                 "requested_qty": 0,
#                 "projected_qty": 0,
#                 "actual_qty": acute_qty,
#                 "reserved_qty_for_production": 0,
#                 "ordered_qty": 0,
#                 "safety_stock": 0,
#             })
#
#             mr_items.append(mr_item)
#
#     if warehouses:
#         mr_items = [item for item in mr_items if item.get("warehouse") in warehouses]
#
#     for mr_item in mr_items:
#         production_plan.append("mr_items", mr_item)
#
#     production_plan.save()
#
#     return production_plan.mr_items
#
#
#
# # # -------------------------------------------
# # # -------------------------------------------












# # -------------------------------------------
# # -------------------------------------------


@frappe.whitelist(allow_guest=True)
def get_items_for_material_requests_a(doc, warehouses=None, method=None):
    """
    Fetch raw materials from BOM for the material request in a Production Plan
    and add them to the `mr_items` table.

    Args:
        doc (Document or str): The Production Plan document.
        warehouses (list): List of warehouses (optional).
        method (str, optional): Optional method argument.
    """

    if isinstance(doc, str):
        production_plan = frappe.get_doc("Production Plan", doc)
    else:
        production_plan = doc

    if not production_plan:
        frappe.throw(_("Invalid Production Plan Document"))

    # Clear existing mr_items
    production_plan.set("mr_items", [])

    mr_items = []

    po_items = production_plan.get("po_items") if production_plan.get("po_items") else production_plan.get("items")

    if not po_items or not any(row.get("item_code") for row in po_items):
        frappe.throw(_("Items to Manufacture are required to pull the Raw Materials."), title=_("Items Required"))

    for data in po_items:
        item_code = data.get("item_code")
        planned_qty = data.get("planned_qty")
        bom_no = data.get("bom_no")
        if not item_code:
            continue

        # # bom_name = frappe.db.get_value("BOM", {"item": item_code, "is_active": 1, "is_default": 1}, "name")
        bom_name = frappe.db.get_value("BOM", {"item": item_code, "is_active": 1, "name": bom_no}, "name")
        if not bom_name:
            frappe.throw(_("No active BOM found for item {0}").format(item_code))

        # frappe.msgprint(str(bom_name), alert=True)


        bom_doc = frappe.get_doc("BOM", bom_name)

        bom_item_detail = frappe.get_all(
            "BOM Item",
            # filters={"parent": bom_name, "bom_no": bom_no},
            filters={"parent": bom_name},
            fields=["item_code", "item_name", "qty", "uom", "description", "conversion_factor"],
        )

        # frappe.msgprint(str("==================="), alert=True)
        # frappe.msgprint(str(bom_item_detail), alert=True)
        # frappe.msgprint(str(bom_item_detail))

        for bom_item in bom_item_detail:
            raw_material_code = bom_item["item_code"]
            raw_material_qty = bom_item["qty"]
            warehouse = production_plan.get("for_warehouse") or data.get("warehouse")

            # Fetch acute_qty for the raw material from tabBin
            acute_qty = frappe.db.sql("""
                SELECT SUM(actual_qty) AS acute_qty
                FROM `tabBin`
                WHERE item_code = %s
            """, raw_material_code, as_dict=True)

            # acute_qty = acute_qty[0].get("acute_qty", 0) if acute_qty else 0

            acute_qty = acute_qty[0].get("acute_qty") if acute_qty else 0
            acute_qty = acute_qty if acute_qty is not None else 0


            # frappe.msgprint(str("*****************"), alert=True)
            # frappe.msgprint(str(acute_qty), alert=True)
            # frappe.msgprint(str(acute_qty))

            required_qty = raw_material_qty * (data.get("planned_qty") or 1)
            ignore_existing_ordered_qty = production_plan.get("ignore_existing_ordered_qty", False)


            if required_qty > acute_qty and not ignore_existing_ordered_qty:
                last_qty = required_qty - acute_qty
            else:
                last_qty = required_qty



            if acute_qty < required_qty or ignore_existing_ordered_qty:
                mr_item = frappe._dict({
                    "item_code": raw_material_code,
                    "warehouse": warehouse,
                    "item_name": bom_item["item_name"],
                    "quantity": last_qty,
                    "uom": bom_item["uom"],
                    "description": bom_item["description"],
                    "schedule_date": data.get("schedule_date"),
                    "material_request_type": data.get("material_request_type") or "Purchase",
                    "conversion_factor": bom_item["conversion_factor"] or 1.0,
                    "requested_qty": 0,
                    "projected_qty": 0,
                    "actual_qty": acute_qty,
                    "reserved_qty_for_production": 0,
                    "ordered_qty": 0,
                    "safety_stock": 0,
                })

                mr_items.append(mr_item)

    if warehouses:
        mr_items = [item for item in mr_items if item.get("warehouse") in warehouses]

    for mr_item in mr_items:
        production_plan.append("mr_items", mr_item)

    production_plan.save()

    return production_plan.mr_items




# # -------------------------------------------
# # -------------------------------------------





























# =======  END  Custom override for get_items_for_mr (Production Plan)  ========
# ========================================================================
# ========================================================================









# ========================================================================
# ========================================================================









# ========================================================================
# ========================================================================
# =======  START  Search for the voucher_no in the Serial and Batch Bundle DocType based on the given Batch No.  ========




@frappe.whitelist(allow_guest=True)
def get_voucher_no_by_batch(batch_no):
    """
    Search for the voucher_no in the Serial and Batch Bundle DocType based on the given Batch No,
    and only return entries where the Stock Entry's docstatus is '0' (Draft).
    """
    voucher_nos = frappe.db.sql("""
        SELECT DISTINCT sab.voucher_no
        FROM `tabSerial and Batch Bundle` sab
        JOIN `tabSerial and Batch Entry` sbe ON sab.name = sbe.parent
        JOIN `tabStock Entry` se ON sab.voucher_no = se.name
        WHERE sbe.batch_no = %s AND se.docstatus = 0  -- Use docstatus for Draft
    """, (batch_no), as_dict=True)

    voucher_no_list = [voucher['voucher_no'] for voucher in voucher_nos]

    return voucher_no_list




# ------------------------------------------------

# @frappe.whitelist(allow_guest=True)
# def get_voucher_no_by_batch(batch_no):
#     """
#     Search for the voucher_no in the Serial and Batch Bundle DocType based on the given Batch No.
#     """
#     voucher_nos = frappe.db.sql("""
#         SELECT DISTINCT sab.voucher_no
#         FROM `tabSerial and Batch Bundle` sab
#         JOIN `tabSerial and Batch Entry` sbe ON sab.name = sbe.parent
#         WHERE sbe.batch_no = %s
#     """, (batch_no), as_dict=True)
#
#     voucher_no_list = [voucher['voucher_no'] for voucher in voucher_nos]
#
#     return voucher_no_list




# =======  END  Search for the voucher_no in the Serial and Batch Bundle DocType based on the given Batch No.  ========
# ========================================================================
# ========================================================================
















# ========================================================================
# ========================================================================
# ========= START Fetch Qty (Finished Item) & UOM (حبة) tie_the_bundle_a_010 ===========





@frappe.whitelist()
def update_finished_item_qty_uom_piece(doc, method=None):
    """
    Updates the Stock Entry items by splitting items into separate rows if:
    - is_finished_item is true
    - UOM is "حبة"
    - qty > tie_the_bundle_a_010
    """

    doc = frappe.get_doc('Stock Entry', doc)

    update_qty_uom_a_012_detail = frappe.get_all(
        "Stock Entry",
        filters={"name": doc.name},
        fields=["update_qty_uom_a_012", ],
    )
    update_qty_uom_a_012_info = update_qty_uom_a_012_detail[0].get('update_qty_uom_a_012')

    stock_entry_items = frappe.get_all(
        "Stock Entry Detail",
        filters={"parent": doc.name},
        fields=["name", "item_code", "qty", "uom", "is_finished_item", "is_scrap_item", "basic_rate", "bom_no", "item_name",
                "standard_deviation_a_020", "t_warehouse"]
    )

    for item in stock_entry_items:
        if item["is_finished_item"] == 1 and item["uom"] == "حبة":
            item_details = frappe.get_value(
                "Item",
                {"item_code": item["item_code"]},
                "tie_the_bundle_a_010"
            )

            if item_details:
                tie_the_bundle_a_010 = item_details

                if item["qty"] < tie_the_bundle_a_010:
                    frappe.msgprint(
                        _(f"Skipping update for item {item['item_code']} because qty ({item['qty']}) is less than tie_the_bundle_a_010 ({tie_the_bundle_a_010})."),
                        alert=True
                    )
                    return

    # if update_qty_uom_a_012_info == 1 or update_qty_uom_a_012_info == 0:
    if update_qty_uom_a_012_info == 0:

        # ======== START Fetch total_cost From BOM ==============
        if isinstance(doc, str):
            stock_entry = frappe.get_doc("Stock Entry", doc)
        else:
            stock_entry = doc

        bom_no = stock_entry.bom_no

        bom_fetch_total_cost = frappe.get_all(
            "BOM",
            filters={"name": bom_no},
            fields=["total_cost"]
        )

        if not bom_fetch_total_cost:
            frappe.throw(_("BOM Total Cost not found."))

        bom_total_cost = bom_fetch_total_cost[0].get('total_cost')


        # # tie_the_bundle_a_010
        # # ==================================================

        # Loop to finished item code
        for item_a in stock_entry_items:
            # if item_a["is_finished_item"] == 1 and item_a["uom"] == "حبة" and item_a["qty"] > 100:
            if item_a["is_finished_item"] == 1 and item_a["uom"] == "حبة":
                item_code_is_finished_item = item_a["item_code"]
                # frappe.msgprint("OK")
                # frappe.msgprint(str(item_code_is_finished_item))
                break

        if not item_code_is_finished_item:
            frappe.msgprint("No finished item found with the specified criteria.")


        # if not item_code_is_finished_item:
        #     frappe.throw("No finished item found that meets the criteria.")

        # Fetch items
        item_tie_the_bundle = frappe.get_all(
            "Item",
            filters={
                "item_code": item_code_is_finished_item
            },
            fields=["name", "item_code", "tie_the_bundle_a_010"]
        )

        # if item_tie_the_bundle:
        #     for item_test in item_tie_the_bundle:
        #         frappe.msgprint(
        #             f"Item Name: {item_test['name']}, Item Code: {item_test['item_code']}, Tie The Bundle: {item_test['tie_the_bundle_a_010']}")
        # else:
        #     frappe.msgprint("No items found with the specified filters.")
        #
        # # frappe.msgprint(str(item_code_is_finished_item))
        # # frappe.msgprint(str(item_tie_the_bundle))


        if item_tie_the_bundle:
            for item_test in item_tie_the_bundle:
                info_item_tie_the_bundle = item_test["tie_the_bundle_a_010"]
                # frappe.msgprint(str(info_item_tie_the_bundle))


        for item_aa in stock_entry_items:
            if item_aa["is_finished_item"] == 1 and item_aa["uom"] == "حبة":
                total_qty = item_aa["qty"]

                if total_qty <= 0:
                    frappe.throw("The total quantity must be greater than zero.")

                whole_qty = int(total_qty)
                decimal_qty = round(total_qty - whole_qty, 2)

                # if decimal_qty > 0:
                #     full_rows = int(total_qty // decimal_qty)
                #     remaining_qty = total_qty % decimal_qty
                # else:
                #     full_rows = 0
                #     remaining_qty = 0


                # frappe.msgprint(f"Total Quantity: {total_qty}")
                # frappe.msgprint(f"Whole Quantity: {whole_qty}")
                # frappe.msgprint(f"Decimal Quantity: {decimal_qty}")
                # # frappe.msgprint(f"Full Rows: {full_rows}")
                # # frappe.msgprint(f"Remaining Quantity: {remaining_qty}")


        # # ======== END Fetch total_cost From BOM ==============

        try:
            for item in stock_entry_items:
                if item["is_finished_item"] == 1 and item["uom"] == "حبة":
                    total_qty = item["qty"]

                    # Get the whole part and the decimal part
                    whole_qty = int(total_qty)
                    decimal_qty = round(total_qty - whole_qty, 2)


                    # # Update the original item to have quantity 1
                    # frappe.db.set_value("Stock Entry Detail", item["name"], "qty", 1)

                    # Update the original item
                    frappe.db.set_value("Stock Entry Detail", item["name"], {
                        # "qty": 1,
                        "qty": info_item_tie_the_bundle,
                        "basic_rate": bom_total_cost,
                        "valuation_rate": bom_total_cost,
                        "basic_amount": bom_total_cost,
                        "amount": bom_total_cost,
                    })

                    full_rows_count = whole_qty // info_item_tie_the_bundle
                    remaining_qty = whole_qty % info_item_tie_the_bundle

                    # # # # Insert rows for the whole quantity
                    # # # for i in range(1, whole_qty):
                    # for i in range(1, full_rows_count + 1):
                    for i in range(1, full_rows_count):
                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_finished_item, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    0,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                                """
                        params = {
                            "parent": doc.name,
                            "item_code": item["item_code"],
                            # "qty": 1,
                            "qty": info_item_tie_the_bundle,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost,
                            "amount": bom_total_cost,
                            "uom": item["uom"],
                            "stock_uom": item["uom"],
                            "bom_no": item["bom_no"],
                            "item_name": item["item_name"],
                            "standard_deviation_a_020": item["standard_deviation_a_020"],
                            "t_warehouse": item["t_warehouse"]
                        }
                        frappe.db.sql(query, params)

                    # # Insert row for the decimal quantity if it exists
                    # if decimal_qty > 0:

                    if remaining_qty > 0 or decimal_qty > 0:
                        last_qty = remaining_qty + decimal_qty
                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_finished_item, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    0,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                                """
                        params = {
                            "parent": doc.name,
                            "item_code": item["item_code"],
                            # "qty": decimal_qty,
                            "qty": last_qty,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost * decimal_qty,
                            "amount": bom_total_cost * decimal_qty,
                            "uom": item["uom"],
                            "stock_uom": item["uom"],
                            "bom_no": item["bom_no"],
                            "item_name": item["item_name"],
                            "standard_deviation_a_020": item["standard_deviation_a_020"],
                            "t_warehouse": item["t_warehouse"]
                        }
                        frappe.db.sql(query, params)

            frappe.db.commit()
            frappe.msgprint(_("Stock Entry items updated successfully."), alert=True)
            doc.reload()

            frappe.db.set_value("Stock Entry", doc, "update_qty_uom_a_012", 1)

        except Exception as e:
            frappe.throw(_("An error occurred: {0}").format(str(e)))

    else:
        pass



# =======  END Fetch Qty (Finished Item) & UOM (حبة)  tie_the_bundle_a_010  ========
# ========================================================================
# ========================================================================




# ========================================================================
# ========================================================================












# ========================================================================
# ========================================================================
# ========= START Fetch Qty (Scrap Item) (Production Items Table) & UOM (حبة) tie_the_bundle_a_010 ===========





@frappe.whitelist()
def update_production_items_qty_uom_piece(doc, method=None):
    """
    Updates the Stock Entry items by splitting items into separate rows if:
    - is_scrap_item is true
    - UOM is "حبة"
    - qty > tie_the_bundle_a_010
    """

    # Fetch the Stock Entry document
    doc = frappe.get_doc('Stock Entry', doc)

    update_production_qty_uom_a_014_detail = frappe.get_all(
        "Stock Entry",
        filters={"name": doc.name},
        fields=["update_production_qty_uom_a_014", ],
    )
    update_production_qty_uom_a_014_info = update_production_qty_uom_a_014_detail[0].get('update_production_qty_uom_a_014')

    # Fetch the Stock Entry Detail items for this stock entry
    stock_entry_items = frappe.get_all(
        "Stock Entry Detail",
        filters={"parent": doc.name},
        fields=[
            "name", "item_code", "qty", "uom", "is_scrap_item","is_finished_item",
            "basic_rate", "bom_no", "item_name", "standard_deviation_a_020",
            "t_warehouse", "stock_uom", "conversion_factor"
        ]
    )

    if update_production_qty_uom_a_014_info == 0:

        # Fetch BOM Total Cost
        bom_total_cost = frappe.db.get_value("BOM", doc.bom_no, "total_cost")
        if not bom_total_cost:
            frappe.throw(_("BOM Total Cost not found for BOM: {0}".format(doc.bom_no)))

        try:

            # for finished_item in stock_entry_items:
            #     if finished_item["is_finished_item"] == 1 and finished_item["uom"] == "حبة":
            #         pass

            for scrap_item in stock_entry_items:
                if scrap_item["is_scrap_item"] and scrap_item["uom"] == "حبة":
                    item_code = scrap_item["item_code"]
                    qty = scrap_item["qty"]




                    tie_the_bundle_a_010 = frappe.db.get_value("Item", scrap_item["item_code"],
                                                               "tie_the_bundle_a_010")
                    if not tie_the_bundle_a_010:
                        frappe.throw(_(f"Bundle size not defined for item {scrap_item['item_code']}"))

                    if scrap_item["qty"] < tie_the_bundle_a_010:
                        frappe.msgprint(
                            _(f"Skipping update for item {scrap_item['item_code']} because qty ({scrap_item['qty']}) is less than tie_the_bundle_a_010 ({tie_the_bundle_a_010})."),
                            alert=True
                        )
                        continue




                    # Fetch tie_the_bundle_a_010 value for the item
                    tie_the_bundle = frappe.db.get_value("Item", item_code, "tie_the_bundle_a_010")
                    if not tie_the_bundle:
                        frappe.throw(_(f"Bundle size not defined for item {item_code}"))

                    # Validate required fields
                    if not scrap_item["stock_uom"]:
                        frappe.throw(_(f"Stock UOM missing for item {item_code}"))
                    if not scrap_item["conversion_factor"]:
                        frappe.throw(_(f"Conversion Factor missing for item {item_code}"))

                    # Calculate whole rows and remaining quantity
                    full_rows_count = int(qty // tie_the_bundle)
                    remaining_qty = qty % tie_the_bundle

                    # Update the original item with one bundle quantity
                    frappe.db.set_value("Stock Entry Detail", scrap_item["name"], {
                        "qty": tie_the_bundle,
                        "basic_rate": bom_total_cost,
                        "valuation_rate": bom_total_cost,
                        "basic_amount": bom_total_cost * tie_the_bundle,
                        "amount": bom_total_cost * tie_the_bundle,
                    })

                    # Insert the full rows for the bundle quantity
                    for i in range(1, full_rows_count):
                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                                """
                        params = {
                            "parent": doc.name,
                            "item_code": scrap_item["item_code"],
                            "qty": tie_the_bundle,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost * tie_the_bundle,
                            "amount": bom_total_cost * tie_the_bundle,
                            "uom": scrap_item["uom"],
                            "stock_uom": scrap_item["uom"],
                            "bom_no": scrap_item["bom_no"],
                            "item_name": scrap_item["item_name"],
                            "standard_deviation_a_020": scrap_item["standard_deviation_a_020"],
                            "t_warehouse": scrap_item["t_warehouse"]
                        }
                        frappe.db.sql(query, params)

                    # Insert the remaining quantity as a new entry if necessary
                    if remaining_qty > 0:
                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                                """
                        params = {
                            "parent": doc.name,
                            "item_code": scrap_item["item_code"],
                            "qty": remaining_qty,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost * remaining_qty,
                            "amount": bom_total_cost * remaining_qty,
                            "uom": scrap_item["uom"],
                            "stock_uom": scrap_item["uom"],
                            "bom_no": scrap_item["bom_no"],
                            "item_name": scrap_item["item_name"],
                            "standard_deviation_a_020": scrap_item["standard_deviation_a_020"],
                            "t_warehouse": scrap_item["t_warehouse"]
                        }
                        frappe.db.sql(query, params)

            # Commit changes and refresh document
            frappe.db.commit()
            frappe.msgprint(_("Stock Entry items updated successfully."), alert=True)
            doc.reload()

            frappe.db.set_value("Stock Entry", doc.name, "update_production_qty_uom_a_014", 1)

        except Exception as e:
            frappe.throw(_("An error occurred: {0}").format(str(e)))
    else:
        pass


# =======  END Fetch Qty (Scrap Item) (Production Items Table) & UOM (حبة)  tie_the_bundle_a_010  ========
# ========================================================================
# ========================================================================






#  ------------------------------------------------------------------------



# ========================================================================
# ========================================================================














# ========================================================================
# ========================================================================
# ======================   UOM (متر) meter ========================
# ========= START Fetch Qty (Finished Item) & UOM (متر) tie_the_bundle_a_010 ===========





@frappe.whitelist()
def update_finished_item_qty_uom_piece_meter(doc, method=None):
    """
    Updates the Stock Entry items by splitting items into separate rows if:
    - is_finished_item is true
    - UOM is "متر"
    - qty > tie_the_bundle_a_010
    """

    doc = frappe.get_doc('Stock Entry', doc)

    update_qty_uom_a_016_detail = frappe.get_all(
        "Stock Entry",
        filters={"name": doc.name},
        fields=["update_qty_uom_a_016", ],
    )
    update_qty_uom_a_016_info = update_qty_uom_a_016_detail[0].get('update_qty_uom_a_016')

    stock_entry_items = frappe.get_all(
        "Stock Entry Detail",
        filters={"parent": doc.name},
        fields=["name", "item_code", "qty", "uom", "is_finished_item", "is_scrap_item", "basic_rate", "bom_no", "item_name",
                "standard_deviation_a_020", "t_warehouse"]
    )

    for item in stock_entry_items:
        if item["is_finished_item"] == 1 and item["uom"] == "متر":
            item_details = frappe.get_value(
                "Item",
                {"item_code": item["item_code"]},
                "tie_the_bundle_a_010"
            )

            if item_details:
                tie_the_bundle_a_010 = item_details

                if item["qty"] < tie_the_bundle_a_010:
                    frappe.msgprint(
                        _(f"Skipping update for item {item['item_code']} because qty ({item['qty']}) is less than tie_the_bundle_a_010 ({tie_the_bundle_a_010})."),
                        alert=True
                    )
                    return

    # if update_qty_uom_a_016_info == 1 or update_qty_uom_a_016_info == 0:
    if update_qty_uom_a_016_info == 0:

        # ======== START Fetch total_cost From BOM ==============
        if isinstance(doc, str):
            stock_entry = frappe.get_doc("Stock Entry", doc)
        else:
            stock_entry = doc

        bom_no = stock_entry.bom_no

        bom_fetch_total_cost = frappe.get_all(
            "BOM",
            filters={"name": bom_no},
            fields=["total_cost"]
        )

        if not bom_fetch_total_cost:
            frappe.throw(_("BOM Total Cost not found."))

        bom_total_cost = bom_fetch_total_cost[0].get('total_cost')


        # # tie_the_bundle_a_010
        # # ==================================================

        # Loop to finished item code
        for item_a in stock_entry_items:
            # if item_a["is_finished_item"] == 1 and item_a["uom"] == "متر" and item_a["qty"] > 100:
            if item_a["is_finished_item"] == 1 and item_a["uom"] == "متر":
                item_code_is_finished_item = item_a["item_code"]
                # frappe.msgprint("OK")
                # frappe.msgprint(str(item_code_is_finished_item))
                break

        if not item_code_is_finished_item:
            frappe.msgprint("No finished item found with the specified criteria.")


        # if not item_code_is_finished_item:
        #     frappe.throw("No finished item found that meets the criteria.")

        # Fetch items
        item_tie_the_bundle = frappe.get_all(
            "Item",
            filters={
                "item_code": item_code_is_finished_item
            },
            fields=["name", "item_code", "tie_the_bundle_a_010"]
        )

        # if item_tie_the_bundle:
        #     for item_test in item_tie_the_bundle:
        #         frappe.msgprint(
        #             f"Item Name: {item_test['name']}, Item Code: {item_test['item_code']}, Tie The Bundle: {item_test['tie_the_bundle_a_010']}")
        # else:
        #     frappe.msgprint("No items found with the specified filters.")
        #
        # # frappe.msgprint(str(item_code_is_finished_item))
        # # frappe.msgprint(str(item_tie_the_bundle))


        if item_tie_the_bundle:
            for item_test in item_tie_the_bundle:
                info_item_tie_the_bundle = item_test["tie_the_bundle_a_010"]
                # frappe.msgprint(str(info_item_tie_the_bundle))


        for item_aa in stock_entry_items:
            if item_aa["is_finished_item"] == 1 and item_aa["uom"] == "متر":
                total_qty = item_aa["qty"]

                if total_qty <= 0:
                    frappe.throw("The total quantity must be greater than zero.")

                whole_qty = int(total_qty)
                decimal_qty = round(total_qty - whole_qty, 2)

                # if decimal_qty > 0:
                #     full_rows = int(total_qty // decimal_qty)
                #     remaining_qty = total_qty % decimal_qty
                # else:
                #     full_rows = 0
                #     remaining_qty = 0


                # frappe.msgprint(f"Total Quantity: {total_qty}")
                # frappe.msgprint(f"Whole Quantity: {whole_qty}")
                # frappe.msgprint(f"Decimal Quantity: {decimal_qty}")
                # # frappe.msgprint(f"Full Rows: {full_rows}")
                # # frappe.msgprint(f"Remaining Quantity: {remaining_qty}")


        # # ======== END Fetch total_cost From BOM ==============

        try:
            for item in stock_entry_items:
                if item["is_finished_item"] == 1 and item["uom"] == "متر":
                    total_qty = item["qty"]

                    # Get the whole part and the decimal part
                    whole_qty = int(total_qty)
                    decimal_qty = round(total_qty - whole_qty, 2)


                    # # Update the original item to have quantity 1
                    # frappe.db.set_value("Stock Entry Detail", item["name"], "qty", 1)

                    # Update the original item
                    frappe.db.set_value("Stock Entry Detail", item["name"], {
                        # "qty": 1,
                        "qty": info_item_tie_the_bundle,
                        "basic_rate": bom_total_cost,
                        "valuation_rate": bom_total_cost,
                        "basic_amount": bom_total_cost,
                        "amount": bom_total_cost,
                    })

                    full_rows_count = whole_qty // info_item_tie_the_bundle
                    remaining_qty = whole_qty % info_item_tie_the_bundle

                    # # # # Insert rows for the whole quantity
                    # # # for i in range(1, whole_qty):
                    # for i in range(1, full_rows_count + 1):
                    for i in range(1, full_rows_count):
                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_finished_item, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    0,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                                """
                        params = {
                            "parent": doc.name,
                            "item_code": item["item_code"],
                            # "qty": 1,
                            "qty": info_item_tie_the_bundle,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost,
                            "amount": bom_total_cost,
                            "uom": item["uom"],
                            "stock_uom": item["uom"],
                            "bom_no": item["bom_no"],
                            "item_name": item["item_name"],
                            "standard_deviation_a_020": item["standard_deviation_a_020"],
                            "t_warehouse": item["t_warehouse"]
                        }
                        frappe.db.sql(query, params)

                    # # Insert row for the decimal quantity if it exists
                    # if decimal_qty > 0:

                    if remaining_qty > 0 or decimal_qty > 0:
                        last_qty = remaining_qty + decimal_qty
                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_finished_item, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    0,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                                """
                        params = {
                            "parent": doc.name,
                            "item_code": item["item_code"],
                            # "qty": decimal_qty,
                            "qty": last_qty,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost * decimal_qty,
                            "amount": bom_total_cost * decimal_qty,
                            "uom": item["uom"],
                            "stock_uom": item["uom"],
                            "bom_no": item["bom_no"],
                            "item_name": item["item_name"],
                            "standard_deviation_a_020": item["standard_deviation_a_020"],
                            "t_warehouse": item["t_warehouse"]
                        }
                        frappe.db.sql(query, params)

            frappe.db.commit()
            frappe.msgprint(_("Stock Entry items updated successfully."), alert=True)
            doc.reload()

            frappe.db.set_value("Stock Entry", doc, "update_qty_uom_a_016", 1)

        except Exception as e:
            frappe.throw(_("An error occurred: {0}").format(str(e)))

    else:
        pass



# =======  END Fetch Qty (Finished Item) & UOM (متر)  tie_the_bundle_a_010  ========
# ========================================================================
# ========================================================================




# ========================================================================
# ========================================================================












# ========================================================================
# ========================================================================
# ======================   UOM (متر) meter ========================
# ========= START Fetch Qty (Scrap Item) (Production Items Table) & UOM (متر) tie_the_bundle_a_010 ===========





@frappe.whitelist()
def update_production_items_qty_uom_piece_meter(doc, method=None):
    """
    Updates the Stock Entry items by splitting items into separate rows if:
    - is_scrap_item is true
    - UOM is "متر"
    - qty > tie_the_bundle_a_010
    """

    # Fetch the Stock Entry document
    doc = frappe.get_doc('Stock Entry', doc)

    update_production_qty_uom_a_018_detail = frappe.get_all(
        "Stock Entry",
        filters={"name": doc.name},
        fields=["update_production_qty_uom_a_018", ],
    )
    update_production_qty_uom_a_018_info = update_production_qty_uom_a_018_detail[0].get('update_production_qty_uom_a_018')

    # Fetch the Stock Entry Detail items for this stock entry
    stock_entry_items = frappe.get_all(
        "Stock Entry Detail",
        filters={"parent": doc.name},
        fields=[
            "name", "item_code", "qty", "uom", "is_scrap_item","is_finished_item",
            "basic_rate", "bom_no", "item_name", "standard_deviation_a_020",
            "t_warehouse", "stock_uom", "conversion_factor"
        ]
    )

    if update_production_qty_uom_a_018_info == 0:

        # Fetch BOM Total Cost
        bom_total_cost = frappe.db.get_value("BOM", doc.bom_no, "total_cost")
        if not bom_total_cost:
            frappe.throw(_("BOM Total Cost not found for BOM: {0}".format(doc.bom_no)))

        try:

            # for finished_item in stock_entry_items:
            #     if finished_item["is_finished_item"] == 1 and finished_item["uom"] == "حبة":
            #         pass

            for scrap_item in stock_entry_items:
                if scrap_item["is_scrap_item"] and scrap_item["uom"] == "متر":
                    item_code = scrap_item["item_code"]
                    qty = scrap_item["qty"]

                    tie_the_bundle_a_010 = frappe.db.get_value("Item", scrap_item["item_code"],
                                                               "tie_the_bundle_a_010")
                    if not tie_the_bundle_a_010:
                        frappe.throw(_(f"Bundle size not defined for item {scrap_item['item_code']}"))

                    if scrap_item["qty"] < tie_the_bundle_a_010:
                        frappe.msgprint(
                            _(f"Skipping update for item {scrap_item['item_code']} because qty ({scrap_item['qty']}) is less than tie_the_bundle_a_010 ({tie_the_bundle_a_010})."),
                            alert=True
                        )
                        continue


                    # Fetch tie_the_bundle_a_010 value for the item
                    tie_the_bundle = frappe.db.get_value("Item", item_code, "tie_the_bundle_a_010")
                    if not tie_the_bundle:
                        frappe.throw(_(f"Bundle size not defined for item {item_code}"))

                    # Validate required fields
                    if not scrap_item["stock_uom"]:
                        frappe.throw(_(f"Stock UOM missing for item {item_code}"))
                    if not scrap_item["conversion_factor"]:
                        frappe.throw(_(f"Conversion Factor missing for item {item_code}"))

                    # Calculate whole rows and remaining quantity
                    full_rows_count = int(qty // tie_the_bundle)
                    remaining_qty = qty % tie_the_bundle

                    # Update the original item with one bundle quantity
                    frappe.db.set_value("Stock Entry Detail", scrap_item["name"], {
                        "qty": tie_the_bundle,
                        "basic_rate": bom_total_cost,
                        "valuation_rate": bom_total_cost,
                        "basic_amount": bom_total_cost * tie_the_bundle,
                        "amount": bom_total_cost * tie_the_bundle,
                    })

                    # Insert the full rows for the bundle quantity
                    for i in range(1, full_rows_count):
                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                                """
                        params = {
                            "parent": doc.name,
                            "item_code": scrap_item["item_code"],
                            "qty": tie_the_bundle,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost * tie_the_bundle,
                            "amount": bom_total_cost * tie_the_bundle,
                            "uom": scrap_item["uom"],
                            "stock_uom": scrap_item["uom"],
                            "bom_no": scrap_item["bom_no"],
                            "item_name": scrap_item["item_name"],
                            "standard_deviation_a_020": scrap_item["standard_deviation_a_020"],
                            "t_warehouse": scrap_item["t_warehouse"]
                        }
                        frappe.db.sql(query, params)

                    # Insert the remaining quantity as a new entry if necessary
                    if remaining_qty > 0:
                        query = """
                                INSERT INTO `tabStock Entry Detail`
                                (idx, parent, item_code, name, qty, basic_rate, valuation_rate, basic_amount, amount, uom, stock_uom, parenttype, parentfield, is_scrap_item, bom_no, conversion_factor, item_name, standard_deviation_a_020, t_warehouse)
                                SELECT
                                    IFNULL(MAX(idx), 0) + 1 AS new_idx,
                                    %(parent)s,
                                    %(item_code)s,
                                    CONCAT('djsr', SUBSTRING(MD5(RAND()), 1, 5), SUBSTRING(MD5(RAND()), 1, 1)),
                                    %(qty)s,
                                    %(basic_rate)s,
                                    %(valuation_rate)s,
                                    %(basic_amount)s,
                                    %(amount)s,
                                    %(uom)s,
                                    %(stock_uom)s,
                                    'Stock Entry',
                                    'items',
                                    1,
                                    %(bom_no)s,
                                    1,
                                    %(item_name)s,
                                    %(standard_deviation_a_020)s,
                                    %(t_warehouse)s
                                FROM
                                    `tabStock Entry Detail`
                                WHERE parent = %(parent)s;
                                """
                        params = {
                            "parent": doc.name,
                            "item_code": scrap_item["item_code"],
                            "qty": remaining_qty,
                            "basic_rate": bom_total_cost,
                            "valuation_rate": bom_total_cost,
                            "basic_amount": bom_total_cost * remaining_qty,
                            "amount": bom_total_cost * remaining_qty,
                            "uom": scrap_item["uom"],
                            "stock_uom": scrap_item["uom"],
                            "bom_no": scrap_item["bom_no"],
                            "item_name": scrap_item["item_name"],
                            "standard_deviation_a_020": scrap_item["standard_deviation_a_020"],
                            "t_warehouse": scrap_item["t_warehouse"]
                        }
                        frappe.db.sql(query, params)

            # Commit changes and refresh document
            frappe.db.commit()
            frappe.msgprint(_("Stock Entry items updated successfully."), alert=True)
            doc.reload()

            frappe.db.set_value("Stock Entry", doc.name, "update_production_qty_uom_a_018", 1)

        except Exception as e:
            frappe.throw(_("An error occurred: {0}").format(str(e)))
    else:
        pass


# =======  END Fetch Qty (Scrap Item) (Production Items Table) & UOM (متر)  tie_the_bundle_a_010  ========
# ========================================================================
# ========================================================================














# ========================================================================
# ========================================================================












# ========================================================================
# ========================================================================
# ======================  Generate Batches & Serials Stock Entry "Manufacture" ========================
# ========= START Generate Batches & Serials Stock Entry "Manufacture" ===========





# from frappe.utils import nowdate, now_datetime

# ====================================





@frappe.whitelist()
def create_batches_for_stock_entry(docname):
    """
    Creates or updates batches for finished and scrap items in Stock Entry (Manufacture).
    - Creates new batch only if item is finished or scrap item
    - Updates batch version if quantity changed (e.g., batch_v1,)
    - Leaves existing bundles unchanged if no quantity change
    - Sets stock_entry_batch_update_version flag when version is updated
    """
    doc = frappe.get_doc("Stock Entry", docname)

    if doc.docstatus != 0 or doc.stock_entry_type != "Manufacture" or not doc.get("bom_check"):
        frappe.throw("Invalid stock entry state.")

    updated = False

    for row in doc.items:
        if not row.is_finished_item and not row.is_scrap_item:
            continue

        qty_changed = row.get("change_qty_a_010") == True

        if not qty_changed and row.serial_and_batch_bundle:
            continue

        timestamp = now_datetime().strftime("%Y%m%d%H%M%S")
        base_batch_id = f"{row.item_code}-{timestamp}-{row.idx}"

        is_version_update = False

        if qty_changed and row.serial_and_batch_bundle:
            existing_bundle = frappe.get_doc("Serial and Batch Bundle", row.serial_and_batch_bundle)
            if existing_bundle.entries:
                old_batch_name = existing_bundle.entries[0].batch_no

                if "_v" in old_batch_name:
                    base_name, version = old_batch_name.rsplit("_v", 1)
                    try:
                        new_version = int(version) + 1
                        batch_id = f"{base_name}_v{new_version}"
                        is_version_update = True
                    except ValueError:
                        batch_id = f"{old_batch_name}_v1"
                        is_version_update = True
                else:
                    batch_id = f"{old_batch_name}_v1"
                    is_version_update = True
            else:
                batch_id = f"{base_batch_id}_v1"
                is_version_update = True
        else:
            batch_id = base_batch_id

        if not frappe.db.exists("Batch", batch_id):
            batch = frappe.new_doc("Batch")
            batch.item = row.item_code
            batch.manufacturing_date = nowdate()
            batch.batch_id = batch_id
            batch.reference_doctype = "Stock Entry"
            batch.reference_name = doc.name
            batch.insert(ignore_permissions=True)
        else:
            batch = frappe.get_doc("Batch", batch_id)

        bundle = frappe.new_doc("Serial and Batch Bundle")
        bundle.item_code = row.item_code
        bundle.type_of_transaction = "Inward"
        bundle.voucher_type = "Stock Entry"
        bundle.reference_doctype = "Stock Entry"
        bundle.reference_name = doc.name
        bundle.company = doc.company
        bundle.warehouse = row.t_warehouse

        bundle.append("entries", {
            "batch_no": batch.name,
            "qty": row.qty,
            "warehouse": row.t_warehouse
        })

        bundle.insert(ignore_permissions=True)

        row.serial_and_batch_bundle = bundle.name

        if qty_changed:
            # row.change_qty_a_010 = False
            if is_version_update:
                row.stock_entry_batch_update_version = 1
            else:
                row.stock_entry_batch_update_version = 0
        else:
            row.stock_entry_batch_update_version = 0

            # frappe.db.set_value("Stock Entry Detail", row.name, "stock_entry_batch_update_version", 1)




        updated = True

    if updated:
        doc.save(ignore_permissions=True)
        # # frappe.msgprint(f"تم تحديث الباتشات بنجاح لـ {doc.name}")
        # validate_finished_good_rate(doc)
        return True
    else:
        # # frappe.msgprint("لا توجد عناصر تحتاج إلى تحديث")
        # validate_finished_good_rate(doc)
        return False







# =======  END  Generate Batches & Serials Stock Entry "Manufacture"  ========
# ========================================================================
# ========================================================================






# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================
# ======================  Default Warehouses for Production Khattab "Manufacture" ========================
# ========= START Default Warehouses for Production Khattab ===========



@frappe.whitelist()
def set_default_warehouses(doc, method=None):
    if doc.default_warehouses_for_production_a_010:
        wh_doc = frappe.get_doc("Default Warehouses for Production Khattab", doc.default_warehouses_for_production_a_010)

        doc.source_warehouse = wh_doc.source_warehouse_a_001 or doc.source_warehouse
        doc.wip_warehouse = wh_doc.work_in_progress_warehouse_a_001 or doc.wip_warehouse
        doc.fg_warehouse = wh_doc.target_warehouse_a_001 or doc.fg_warehouse
        doc.scrap_warehouse = wh_doc.scrap_warehouse_a_001 or doc.scrap_warehouse

    else:
        mfg_settings = frappe.get_single("Manufacturing Settings")

        doc.wip_warehouse = mfg_settings.default_wip_warehouse or doc.wip_warehouse
        doc.fg_warehouse = mfg_settings.default_fg_warehouse or doc.fg_warehouse
        doc.scrap_warehouse = mfg_settings.default_scrap_warehouse or doc.scrap_warehouse






# =======  END  Default Warehouses for Production Khattab  ========
# ========================================================================
# ========================================================================




# ========================================================================
# ========================================================================
# =======  START  batch_scanner_input "Stock Entry"  ========






@frappe.whitelist()
def get_batch_item_details_type_mt(batch_no, company=None, stock_entry_name=None):
    """
    Return item, item_name, warehouse and qty for a batch.
    Returns warehouse-specific quantity only.
    """
    try:
        if not frappe.db.exists("Batch", batch_no):
            frappe.throw(_("الباتش {0} غير موجود").format(batch_no))

        batch = frappe.get_doc("Batch", batch_no)
        item_code = batch.item
        item_name = batch.item_name

        stock_uom = frappe.db.get_value("Item", item_code, "stock_uom")

        from_warehouse = None
        if stock_entry_name and frappe.db.exists("Stock Entry", stock_entry_name):
            from_warehouse = frappe.db.get_value("Stock Entry", stock_entry_name, "from_warehouse")

        warehouses_with_stock = frappe.db.sql("""
            SELECT 
                warehouse,
                SUM(actual_qty) as qty
            FROM 
                `tabStock Ledger Entry`
            WHERE 
                item_code = %(item_code)s 
                AND batch_no = %(batch_no)s
                AND is_cancelled = 0
            GROUP BY 
                warehouse
            HAVING 
                SUM(actual_qty) > 0
            ORDER BY 
                SUM(actual_qty) DESC
        """, {
            'item_code': item_code,
            'batch_no': batch_no
        }, as_dict=1)

        if not warehouses_with_stock:
            frappe.logger().debug(
                f"No stock found with is_cancelled filter for batch {batch_no}, trying without filter")
            warehouses_with_stock = frappe.db.sql("""
                SELECT 
                    warehouse,
                    SUM(actual_qty) as qty
                FROM 
                    `tabStock Ledger Entry`
                WHERE 
                    item_code = %(item_code)s 
                    AND batch_no = %(batch_no)s
                GROUP BY 
                    warehouse
                HAVING 
                    SUM(actual_qty) > 0
                ORDER BY 
                    SUM(actual_qty) DESC
            """, {
                'item_code': item_code,
                'batch_no': batch_no
            }, as_dict=1)

        if not warehouses_with_stock:
            try:
                frappe.logger().debug(f"Using get_batch_qty for batch {batch_no}")
                from erpnext.stock.doctype.batch.batch import get_batch_qty

                batch_qty_result = get_batch_qty(batch_no=batch_no, warehouse=None)

                if batch_qty_result:
                    warehouses_with_stock = []

                    if isinstance(batch_qty_result, dict):
                        for wh, qty in batch_qty_result.items():
                            if qty and float(qty) > 0:
                                warehouses_with_stock.append({
                                    'warehouse': wh,
                                    'qty': float(qty)
                                })
                    elif isinstance(batch_qty_result, list):
                        warehouses_with_stock = [w for w in batch_qty_result if w.get('qty', 0) > 0]

                    if warehouses_with_stock:
                        warehouses_with_stock = sorted(warehouses_with_stock, key=lambda x: x.get('qty', 0),
                                                       reverse=True)
            except Exception as e:
                frappe.logger().error(f"Error in get_batch_qty: {str(e)}")

        frappe.logger().debug(f"Final warehouses found for batch {batch_no}: {warehouses_with_stock}")

        if from_warehouse and warehouses_with_stock:
            filtered = [w for w in warehouses_with_stock if w.get('warehouse') == from_warehouse]
            if filtered:
                return {
                    "item_code": item_code,
                    "item_name": item_name,
                    "warehouse": filtered[0].get('warehouse'),
                    "qty": float(filtered[0].get('qty', 0)),
                    "stock_uom": stock_uom,
                    "batch_no": batch_no
                }

        if len(warehouses_with_stock) > 1:
            return {
                "item_code": item_code,
                "item_name": item_name,
                "warehouse": None,
                "qty": 0,
                "stock_uom": stock_uom,
                "multiple_warehouses": True,
                "warehouses": warehouses_with_stock,
                "batch_no": batch_no
            }
        elif len(warehouses_with_stock) == 1:
            wh = warehouses_with_stock[0].get('warehouse')
            qty = float(warehouses_with_stock[0].get('qty', 0))

            return {
                "item_code": item_code,
                "item_name": item_name,
                "warehouse": wh,
                "qty": qty,
                "stock_uom": stock_uom,
                "batch_no": batch_no,
                "single_warehouse": True
            }
        else:
            # frappe.msgprint(_("لا يوجد رصيد متاح للباتش {0}").format(batch_no), indicator='orange')
            return {
                "item_code": item_code,
                "item_name": item_name,
                "warehouse": None,
                "qty": 0,
                "stock_uom": stock_uom,
                "batch_no": batch_no,
                "no_stock": True
            }

    except Exception as e:
        error_msg = str(e)
        frappe.log_error(
            f"Error in get_batch_item_details_type_mt for batch {batch_no}: {error_msg}",
            "Batch Scanner Error"
        )
        frappe.throw(_("خطأ في جلب بيانات الباتش: {0}").format(error_msg))







# =======  END  batch_scanner_input "Stock Entry"  ========
# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================



# # ========================================================================
# # ========================================================================
# # =======  START  batch_scanner_input "Delivery Note"  ========
#
#
#
#
#
# @frappe.whitelist()
# def get_batch_item_details_type_dn(batch_no, company=None, delivery_note_name=None, set_warehouse=None):
#     try:
#         if not frappe.db.exists("Batch", batch_no):
#             frappe.throw(_("الباتش {0} غير موجود").format(batch_no))
#
#         batch = frappe.get_doc("Batch", batch_no)
#         item_code = batch.item
#         item_name = batch.item_name
#
#         stock_uom = frappe.db.get_value("Item", item_code, "stock_uom")
#
#         doc_set_warehouse = set_warehouse or None
#
#         if not doc_set_warehouse and delivery_note_name and frappe.db.exists("Delivery Note", delivery_note_name):
#             try:
#                 doc = frappe.get_doc("Delivery Note", delivery_note_name)
#                 doc_set_warehouse = doc.get("set_warehouse") or None
#             except Exception:
#                 doc_set_warehouse = None
#
#         warehouses_with_stock = frappe.db.sql("""
#             SELECT
#                 warehouse,
#                 SUM(actual_qty) as qty
#             FROM
#                 `tabStock Ledger Entry`
#             WHERE
#                 item_code = %(item_code)s
#                 AND batch_no = %(batch_no)s
#                 AND is_cancelled = 0
#             GROUP BY
#                 warehouse
#             HAVING
#                 SUM(actual_qty) > 0
#             ORDER BY
#                 SUM(actual_qty) DESC
#         """, {
#             'item_code': item_code,
#             'batch_no': batch_no
#         }, as_dict=1)
#
#         if not warehouses_with_stock:
#             warehouses_with_stock = frappe.db.sql("""
#                 SELECT
#                     warehouse,
#                     SUM(actual_qty) as qty
#                 FROM
#                     `tabStock Ledger Entry`
#                 WHERE
#                     item_code = %(item_code)s
#                     AND batch_no = %(batch_no)s
#                 GROUP BY
#                     warehouse
#                 HAVING
#                     SUM(actual_qty) > 0
#                 ORDER BY
#                     SUM(actual_qty) DESC
#             """, {
#                 'item_code': item_code,
#                 'batch_no': batch_no
#             }, as_dict=1)
#
#         if not warehouses_with_stock:
#             try:
#                 from erpnext.stock.doctype.batch.batch import get_batch_qty
#                 batch_qty_result = get_batch_qty(batch_no=batch_no, warehouse=None)
#
#                 if batch_qty_result:
#                     warehouses_with_stock = []
#
#                     if isinstance(batch_qty_result, dict):
#                         for wh, qty in batch_qty_result.items():
#                             if qty and float(qty) > 0:
#                                 warehouses_with_stock.append({
#                                     'warehouse': wh,
#                                     'qty': float(qty)
#                                 })
#                     elif isinstance(batch_qty_result, list):
#                         warehouses_with_stock = [w for w in batch_qty_result if w.get('qty', 0) > 0]
#
#                     if warehouses_with_stock:
#                         warehouses_with_stock = sorted(warehouses_with_stock, key=lambda x: x.get('qty', 0),
#                                                        reverse=True)
#             except Exception as e:
#                 frappe.logger().error(f"Error in get_batch_qty: {str(e)}")
#
#         if doc_set_warehouse and warehouses_with_stock:
#             filtered = [w for w in warehouses_with_stock if w.get('warehouse') == doc_set_warehouse]
#             if filtered:
#                 return {
#                     "item_code": item_code,
#                     "item_name": item_name,
#                     "warehouse": filtered[0].get('warehouse'),
#                     "qty": float(filtered[0].get('qty', 0)),
#                     "stock_uom": stock_uom,
#                     "batch_no": batch_no
#                 }
#
#         if len(warehouses_with_stock) > 1:
#             return {
#                 "item_code": item_code,
#                 "item_name": item_name,
#                 "warehouse": None,
#                 "qty": 0,
#                 "stock_uom": stock_uom,
#                 "multiple_warehouses": True,
#                 "warehouses": warehouses_with_stock,
#                 "batch_no": batch_no
#             }
#         elif len(warehouses_with_stock) == 1:
#             wh = warehouses_with_stock[0].get('warehouse')
#             qty = float(warehouses_with_stock[0].get('qty', 0))
#
#             return {
#                 "item_code": item_code,
#                 "item_name": item_name,
#                 "warehouse": wh,
#                 "qty": qty,
#                 "stock_uom": stock_uom,
#                 "batch_no": batch_no,
#                 "single_warehouse": True
#             }
#         else:
#             return {
#                 "item_code": item_code,
#                 "item_name": item_name,
#                 "warehouse": None,
#                 "qty": 0,
#                 "stock_uom": stock_uom,
#                 "batch_no": batch_no,
#                 "no_stock": True
#             }
#
#     except Exception as e:
#         error_msg = str(e)
#         frappe.log_error(
#             f"Error in get_batch_item_details_type_dn for batch {batch_no}: {error_msg}",
#             "Batch Scanner Error"
#         )
#         frappe.throw(_("خطأ في جلب بيانات الباتش: {0}").format(error_msg))
#
#
#
#
#
#
#
# # =======  END  batch_scanner_input "Delivery Note"  ========
# # ========================================================================
# # ========================================================================



# ========================================================================
# ========================================================================
# # =======  START  batch_scanner_input "Delivery Note" V_2 ========







# =======  --------------------------  ========




@frappe.whitelist()
def get_delivery_note_scanner_mode():

    user = frappe.session.user

    user_enabled = frappe.db.get_value(
        "User",
        user,
        "active_batch_scanner_mode_delivery_note_a_001"
    )

    return {
        "user_enabled": 1 if user_enabled else 0
    }




@frappe.whitelist()
def get_batch_item_details_type_dn(batch_no, company=None, delivery_note_name=None, set_warehouse=None):
    try:
        if not frappe.db.exists("Batch", batch_no):
            frappe.throw(_("الباتش {0} غير موجود").format(batch_no))

        batch     = frappe.get_doc("Batch", batch_no)
        item_code = batch.item
        item_name = batch.item_name
        stock_uom = frappe.db.get_value("Item", item_code, "stock_uom")

        doc_set_warehouse = set_warehouse or None

        if not doc_set_warehouse and delivery_note_name and frappe.db.exists("Delivery Note", delivery_note_name):
            try:
                doc = frappe.get_doc("Delivery Note", delivery_note_name)
                doc_set_warehouse = doc.get("set_warehouse") or None
            except Exception:
                doc_set_warehouse = None

        warehouses_with_stock = frappe.db.sql("""
            SELECT warehouse, SUM(actual_qty) as qty
            FROM `tabStock Ledger Entry`
            WHERE item_code = %(item_code)s
              AND batch_no = %(batch_no)s
              AND is_cancelled = 0
            GROUP BY warehouse
            HAVING SUM(actual_qty) > 0
            ORDER BY SUM(actual_qty) DESC
        """, {'item_code': item_code, 'batch_no': batch_no}, as_dict=1)

        if not warehouses_with_stock:
            warehouses_with_stock = frappe.db.sql("""
                SELECT warehouse, SUM(actual_qty) as qty
                FROM `tabStock Ledger Entry`
                WHERE item_code = %(item_code)s
                  AND batch_no = %(batch_no)s
                GROUP BY warehouse
                HAVING SUM(actual_qty) > 0
                ORDER BY SUM(actual_qty) DESC
            """, {'item_code': item_code, 'batch_no': batch_no}, as_dict=1)

        if not warehouses_with_stock:
            try:
                from erpnext.stock.doctype.batch.batch import get_batch_qty
                batch_qty_result = get_batch_qty(batch_no=batch_no, warehouse=None)
                if batch_qty_result:
                    warehouses_with_stock = []
                    if isinstance(batch_qty_result, dict):
                        for wh, qty in batch_qty_result.items():
                            if qty and float(qty) > 0:
                                warehouses_with_stock.append({'warehouse': wh, 'qty': float(qty)})
                    elif isinstance(batch_qty_result, list):
                        warehouses_with_stock = [w for w in batch_qty_result if w.get('qty', 0) > 0]
                    if warehouses_with_stock:
                        warehouses_with_stock = sorted(
                            warehouses_with_stock, key=lambda x: x.get('qty', 0), reverse=True
                        )
            except Exception as e:
                frappe.logger().error(f"Error in get_batch_qty: {str(e)}")

        if doc_set_warehouse and warehouses_with_stock:
            filtered = [w for w in warehouses_with_stock if w.get('warehouse') == doc_set_warehouse]
            if filtered:
                return {
                    "item_code": item_code, "item_name": item_name,
                    "warehouse": filtered[0].get('warehouse'),
                    "qty": float(filtered[0].get('qty', 0)),
                    "stock_uom": stock_uom, "batch_no": batch_no
                }

        if len(warehouses_with_stock) > 1:
            return {
                "item_code": item_code, "item_name": item_name,
                "warehouse": None, "qty": 0, "stock_uom": stock_uom,
                "multiple_warehouses": True, "warehouses": warehouses_with_stock,
                "batch_no": batch_no
            }
        elif len(warehouses_with_stock) == 1:
            return {
                "item_code": item_code, "item_name": item_name,
                "warehouse": warehouses_with_stock[0].get('warehouse'),
                "qty": float(warehouses_with_stock[0].get('qty', 0)),
                "stock_uom": stock_uom, "batch_no": batch_no, "single_warehouse": True
            }
        else:
            return {
                "item_code": item_code, "item_name": item_name,
                "warehouse": None, "qty": 0, "stock_uom": stock_uom,
                "batch_no": batch_no, "no_stock": True
            }

    except Exception as e:
        error_msg = str(e)
        frappe.log_error(
            f"Error in get_batch_item_details_type_dn for batch {batch_no}: {error_msg}",
            "Batch Scanner Error"
        )
        frappe.throw(_("خطأ في جلب بيانات الباتش: {0}").format(error_msg))


# =======================================================
# Get SO item details for a specific item_code
# Used when adding items via batch scanner to fill required
# =======================================================
@frappe.whitelist()
def get_so_item_detail_for_dn(sales_order, item_code, delivery_note_name=None):
    """
    Returns SO item reference data needed for Delivery Note Item row:
        against_sales_order : SO name
        so_detail           : SO child row name (required by ERPNext)
        rate                : SO rate
        price_list_rate     : SO price list rate
        remaining_qty       : qty still allowed to deliver
    Allows partial delivery (split DN) — does NOT block,
    only returns remaining for UI validation.
    """
    if delivery_note_name in (None, '', 'null', 'undefined'):
        delivery_note_name = None

    if not sales_order or not item_code:
        return {}

    if not frappe.db.exists("Sales Order", sales_order):
        return {}

    so_doc = frappe.get_doc("Sales Order", sales_order)

    # Find the SO item row for this item_code
    so_item_row = None
    for so_row in so_doc.items:
        if so_row.item_code == item_code:
            so_item_row = so_row
            break

    if not so_item_row:
        return {}

    # Get qty already delivered in other submitted DNs
    delivered_map = _get_delivered_qty_for_so_dn(sales_order, delivery_note_name)
    delivered_qty = frappe.utils.flt(delivered_map.get(item_code, 0))
    remaining_qty = max(0.0, frappe.utils.flt(so_item_row.qty) - delivered_qty)

    return {
        "against_sales_order": sales_order,
        "so_detail"          : so_item_row.name,
        "rate"               : frappe.utils.flt(so_item_row.rate),
        "price_list_rate"    : frappe.utils.flt(so_item_row.price_list_rate or so_item_row.rate),
        "so_qty"             : frappe.utils.flt(so_item_row.qty),
        "delivered_qty"      : delivered_qty,
        "remaining_qty"      : remaining_qty
    }


# =======================================================
# Get Sales Order details for the reference/check table
# Returns per-item: so_qty, rate, delivered_qty, remaining_qty
# Accounts for split DNs (multiple DNs for same SO)
# =======================================================
@frappe.whitelist()
def get_so_details_for_check_table_dn(sales_order, delivery_note_name=None):
    """
    Returns SO item data for populating the check/reference table.
    Each item includes:
        item_code, item_name,
        so_qty        (total ordered qty in SO),
        rate          (SO rate),
        delivered_qty (qty delivered in OTHER submitted DNs),
        remaining_qty (so_qty - delivered_qty)
    """
    if delivery_note_name in (None, '', 'null', 'undefined'):
        delivery_note_name = None

    if not sales_order or not frappe.db.exists("Sales Order", sales_order):
        return {"items": []}

    so_doc = frappe.get_doc("Sales Order", sales_order)

    # Build aggregated item map (handles duplicate items across SO lines)
    so_items_map = {}
    for so_row in so_doc.items:
        code = so_row.item_code
        if code not in so_items_map:
            so_items_map[code] = {
                "item_code": code,
                "item_name": so_row.item_name or '',
                "so_qty"   : frappe.utils.flt(so_row.qty),
                "rate"     : frappe.utils.flt(so_row.rate),
            }
        else:
            so_items_map[code]["so_qty"] += frappe.utils.flt(so_row.qty)

    # Qty already delivered in other submitted DNs for this SO
    delivered_map = _get_delivered_qty_for_so_dn(sales_order, delivery_note_name)

    items_result = []
    for code, data in so_items_map.items():
        so_qty    = data["so_qty"]
        delivered = frappe.utils.flt(delivered_map.get(code, 0))
        remaining = max(0.0, so_qty - delivered)

        items_result.append({
            "item_code"    : code,
            "item_name"    : data["item_name"],
            "so_qty"       : so_qty,
            "rate"         : data["rate"],
            "delivered_qty": delivered,
            "remaining_qty": remaining
        })

    return {"items": items_result}


# =======================================================
# Validate Delivery Note items against Sales Order
# Checks qty (scanner or row) against remaining SO qty
# Enforces SO rate — allows partial delivery (split DN)
# =======================================================
@frappe.whitelist()
def validate_dn_items_against_so(sales_order, items, delivery_note_name=None,
                                  scanner_qty=0, scanner_batch=''):
    import json

    if delivery_note_name in (None, '', 'null', 'undefined'):
        delivery_note_name = None

    if not sales_order or str(sales_order).strip() in ('', '0', 'null', 'undefined'):
        return {"success": False, "errors": [], "updated_items": []}

    sales_order = str(sales_order).strip()

    if isinstance(items, str):
        try:
            items = json.loads(items)
        except Exception:
            items = []

    if not items:
        return {"success": True, "errors": [], "updated_items": []}

    scanner_qty_flt     = frappe.utils.flt(scanner_qty)
    scanner_batch_clean = (scanner_batch or '').strip()

    if not frappe.db.exists("Sales Order", sales_order):
        return {"success": False, "errors": [], "updated_items": []}

    so_doc = frappe.get_doc("Sales Order", sales_order)

    # Build item map — keep so_detail (child row name) per item_code
    so_items_map = {}
    for so_row in so_doc.items:
        code = so_row.item_code
        if code not in so_items_map:
            so_items_map[code] = {
                "so_qty"         : frappe.utils.flt(so_row.qty),
                "rate"           : frappe.utils.flt(so_row.rate),
                "price_list_rate": frappe.utils.flt(so_row.price_list_rate or so_row.rate),
                "uom"            : so_row.uom,
                "stock_uom"      : so_row.stock_uom,
                "item_name"      : so_row.item_name,
                "so_detail"      : so_row.name   # child row name
            }
        else:
            so_items_map[code]["so_qty"] += frappe.utils.flt(so_row.qty)

    delivered_map = _get_delivered_qty_for_so_dn(sales_order, delivery_note_name)

    errors        = []
    updated_items = []

    for item in items:
        item_code = (item.get('item_code') or '').strip()
        if not item_code:
            continue

        row_qty   = frappe.utils.flt(item.get('qty',  0))
        row_rate  = frappe.utils.flt(item.get('rate', 0))
        row_batch = (item.get('batch_no') or '').strip()

        if item_code not in so_items_map:
            errors.append(f"Item {item_code} is not in Sales Order {sales_order}.")
            continue

        so_data    = so_items_map[item_code]
        so_qty     = so_data["so_qty"]
        so_rate    = so_data["rate"]
        so_pl_rate = so_data["price_list_rate"]
        so_detail  = so_data["so_detail"]

        other_dn_qty = frappe.utils.flt(delivered_map.get(item_code, 0))
        remaining    = max(0.0, so_qty - other_dn_qty)

        effective_qty = row_qty

        if scanner_qty_flt > 0:
            use_scanner = not scanner_batch_clean or scanner_batch_clean == row_batch
            if use_scanner:
                if scanner_qty_flt > remaining:
                    errors.append(
                        f"Item {item_code} (batch: {row_batch or '-'}): "
                        f"Scanner qty {scanner_qty_flt} exceeds remaining SO qty "
                        f"{remaining}. Adjusted to {remaining}."
                    )
                    effective_qty = remaining
                else:
                    effective_qty = scanner_qty_flt
        else:
            if row_qty > remaining:
                errors.append(
                    f"Item {item_code} (batch: {row_batch or '-'}): "
                    f"Qty {row_qty} exceeds remaining SO qty {remaining}. "
                    f"Adjusted to {remaining}."
                )
                effective_qty = remaining

        if row_rate and abs(row_rate - so_rate) > 0.001:
            errors.append(
                f"Item {item_code}: rate ({row_rate}) differs from "
                f"SO rate ({so_rate}). SO rate applied."
            )

        effective_rate = so_rate

        updated_items.append({
            "item_code"      : item_code,
            "batch_no"       : row_batch,
            "qty"            : effective_qty,
            "rate"           : effective_rate,
            "price_list_rate": so_pl_rate,
            "amount"         : effective_qty * effective_rate,
            # Include SO reference fields so JS can set them on the row
            "against_sales_order": sales_order,
            "so_detail"          : so_detail
        })

    return {
        "success"      : len(errors) == 0,
        "errors"       : errors,
        "updated_items": updated_items
    }


# =======================================================
# Helper: qty already delivered in submitted DNs for a SO
# Excludes current document to handle split DN scenario
# =======================================================
def _get_delivered_qty_for_so_dn(sales_order, exclude_delivery_note=None):
    extra = ""
    args  = {"sales_order": sales_order}

    if exclude_delivery_note:
        extra = "AND dn.name != %(exclude_dn)s"
        args["exclude_dn"] = exclude_delivery_note

    rows = frappe.db.sql(f"""
        SELECT dni.item_code, SUM(dni.qty) AS delivered_qty
        FROM `tabDelivery Note Item` dni
        INNER JOIN `tabDelivery Note` dn ON dn.name = dni.parent
        WHERE dni.against_sales_order = %(sales_order)s
          AND dn.docstatus = 1
          AND dn.is_return  = 0
          {extra}
        GROUP BY dni.item_code
    """, args, as_dict=1)

    return {r.item_code: frappe.utils.flt(r.delivered_qty) for r in rows}






# =======  --------------------------------  ========






# # =======  END  batch_scanner_input "Delivery Note" V_2 ========
# ========================================================================
# ========================================================================




# ========================================================================
# ========================================================================








# ========================================================================
# ========================================================================
# =======  START  Material Transfer for Manufacture  "Stock Entry" Update "material_transfer_for_manufacture_khattab_a_01" ========





# @frappe.whitelist()
def update_work_order_material_transfer(doc, method=None):
    """
    - This function is called when submitting
        a Stock Entry of type "Material Transfer for Manufacture."

    - It searches for Serial and Batch Bundles of type "Inward"
        linked to this Stock Entry and updates
        the 'material_transfer_for_manufacture_khattab_a_01_a' table in the linked Work Order.
    """

    is_app_active = frappe.db.get_single_value("activating_settings_omsteel_test_001_application",
                                               "activating_material_transfer_for_manufacture_in_work_order")

    if not is_app_active:
        return {"success": True, "message": "Feature deactivated — skipping bundle creation"}


    # if doc.stock_entry_type != "نقل المواد لتصنيع":
    if doc.stock_entry_type != "Material Transfer for Manufacture":
        return

    if not doc.work_order:
        return

    try:
        work_order = frappe.get_doc("Work Order", doc.work_order)

        batch_data_list = []

        inward_bundles = frappe.get_all(
            "Serial and Batch Bundle",
            filters={
                "voucher_type": "Stock Entry",
                "voucher_no": doc.name,
                "type_of_transaction": "Inward",
                "docstatus": ["<", 2]
            },
            fields=["name", "warehouse"]
        )


        # frappe.msgprint("--------------------------")
        # frappe.msgprint(str(inward_bundles))
        # frappe.msgprint("--------------------------")


        if not inward_bundles:
            frappe.msgprint(
                _("تنبيه: لم يتم العثور على Serial and Batch Bundle من نوع 'نحو الداخل' مرتبط بهذا Stock Entry"),
                alert=True,
                indicator="orange"
            )
            return

        for bundle_info in inward_bundles:
            try:
                batch_bundle = frappe.get_doc("Serial and Batch Bundle", bundle_info.name)

                for entry in batch_bundle.entries:
                    if entry.batch_no and entry.qty:
                        batch_data = {
                            "batch_no_a": entry.batch_no,
                            "qty_a": entry.qty,
                            "warehouse_a": batch_bundle.warehouse,
                            "naming_series_a": batch_bundle.name
                        }
                        batch_data_list.append(batch_data)

            except frappe.DoesNotExistError:
                frappe.log_error(
                    f"Serial and Batch Bundle {bundle_info.name} not found",
                    "Material Transfer Tracking Error"
                )
                continue

        if batch_data_list:

            for batch_data in batch_data_list:
                work_order.append("material_transfer_for_manufacture_khattab_a_01_a", batch_data)

            work_order.flags.ignore_permissions = True
            work_order.flags.ignore_validate_update_after_submit = True
            work_order.save()

            frappe.msgprint(
                _("تم تحديث بيانات نقل المواد في أمر العمل {0} - تم إضافة {1} صف").format(
                    work_order.name,
                    len(batch_data_list)
                ),
                alert=True,
                indicator="green"
            )
        else:
            frappe.msgprint(
                _("تنبيه: لم يتم العثور على بيانات batch في Serial and Batch Bundles"),
                alert=True,
                indicator="orange"
            )

    except Exception as e:
        frappe.log_error(
            message=frappe.get_traceback(),
            title=f"Error updating Work Order {doc.work_order} from Stock Entry {doc.name}"
        )
        frappe.throw(
            _("حدث خطأ أثناء تحديث أمر العمل: {0}").format(str(e))
        )









# =======  END  Material Transfer for Manufacture  "Stock Entry" Update "material_transfer_for_manufacture_khattab_a_01" ==========
# ========================================================================
# ========================================================================








# ========================================================================
# ========================================================================
# =======  START  Manufacture  "Stock Entry" Update "manufacture_khattab_a_01_a" ==========







@frappe.whitelist()
def create_outward_batch_bundle_for_manufacture(doc, method=None):
    """
    1. Get batches from Work Order's material_transfer table
    2. Aggregate by (batch_no + warehouse + item_code)
    3. Match with Stock Entry items (excluding finished/scrap)
    4. Create Outward Serial and Batch Bundles
    5. Update serial_and_batch_bundle field for consumed items
    6. Move consumed batches to manufacture table
    7. Remove consumed batches from material_transfer table
    """

    is_app_active = frappe.db.get_single_value("activating_settings_omsteel_test_001_application",
                                               "activating_material_transfer_for_manufacture_in_work_order")

    if not is_app_active:
        return {"success": True, "message": "Feature deactivated — skipping bundle creation"}

    if isinstance(doc, str):
        doc = frappe.get_doc("Stock Entry", doc)

    if doc.stock_entry_type != "Manufacture":
        return {"success": False, "message": "Not a Manufacture Stock Entry"}

    if not doc.work_order:
        return {"success": False, "message": "No Work Order linked"}

    try:
        work_order = frappe.get_doc("Work Order", doc.work_order)

        if not work_order.material_transfer_for_manufacture_khattab_a_01_a:
            frappe.msgprint(
                _("تنبيه: لا توجد بيانات نقل مواد في أمر العمل {0}").format(work_order.name),
                alert=True,
                indicator="orange"
            )
            return {"success": False, "message": "No material transfer data"}

        available_batches = {}

        for transfer_row in work_order.material_transfer_for_manufacture_khattab_a_01_a:
            batch_no = transfer_row.batch_no_a
            qty = transfer_row.qty_a
            warehouse = transfer_row.warehouse_a

            if not (batch_no and qty and warehouse):
                continue

            try:
                qty = float(qty)
            except (ValueError, TypeError):
                frappe.log_error(
                    f"Invalid quantity '{qty}' for batch {batch_no}",
                    "Manufacture Batch Tracking"
                )
                continue

            item_code = frappe.db.get_value("Batch", batch_no, "item")

            if not item_code:
                frappe.log_error(
                    f"Cannot find item_code for batch {batch_no}",
                    "Manufacture Batch Tracking"
                )
                continue

            key = f"{batch_no}_{warehouse}_{item_code}"

            if key not in available_batches:
                available_batches[key] = {
                    "batch_no": batch_no,
                    "warehouse": warehouse,
                    "item_code": item_code,
                    "available_qty": 0,
                    "naming_series": transfer_row.naming_series_a
                }

            available_batches[key]["available_qty"] += qty

        consumed_batches = {}

        for item_row in doc.items:
            if item_row.is_finished_item or item_row.is_scrap_item:
                continue

            item_code = item_row.item_code
            warehouse = item_row.s_warehouse
            required_qty = float(item_row.qty or 0)

            for key, batch_data in available_batches.items():
                if (batch_data["item_code"] == item_code and
                        batch_data["warehouse"] == warehouse and
                        required_qty > 0):

                    batch_no = batch_data["batch_no"]
                    available_qty = batch_data["available_qty"]

                    qty_to_consume = min(required_qty, available_qty)

                    if qty_to_consume > 0:
                        consumed_key = f"{batch_no}_{warehouse}_{item_code}"

                        if consumed_key not in consumed_batches:
                            consumed_batches[consumed_key] = {
                                "batch_no": batch_no,
                                "warehouse": warehouse,
                                "item_code": item_code,
                                "consumed_qty": 0,
                                "naming_series": batch_data["naming_series"]
                            }

                        consumed_batches[consumed_key]["consumed_qty"] += qty_to_consume
                        required_qty -= qty_to_consume
                        available_batches[key]["available_qty"] -= qty_to_consume

        if not consumed_batches:
            frappe.msgprint(
                _("تنبيه: لا توجد batches مطابقة للاستهلاك"),
                alert=True,
                indicator="orange"
            )
            return {"success": False, "message": "No matching batches"}

        items_with_bundles = {}

        for key, batch_data in consumed_batches.items():
            item_code = batch_data["item_code"]
            warehouse = batch_data["warehouse"]

            item_key = f"{item_code}_{warehouse}"

            if item_key not in items_with_bundles:
                bundle = frappe.new_doc("Serial and Batch Bundle")
                bundle.item_code = item_code
                bundle.warehouse = warehouse
                bundle.type_of_transaction = "Outward"
                bundle.voucher_type = "Stock Entry"
                bundle.voucher_no = doc.name
                bundle.company = doc.company
                bundle.reference_doctype = "Stock Entry"
                bundle.reference_name = doc.name

                items_with_bundles[item_key] = bundle

            bundle = items_with_bundles[item_key]
            bundle.append("entries", {
                "batch_no": batch_data["batch_no"],
                "qty": batch_data["consumed_qty"],
                "warehouse": warehouse
            })

        bundles_created = 0
        updated_rows = []

        for item_key, bundle in items_with_bundles.items():
            bundle.insert(ignore_permissions=True)
            bundles_created += 1

            item_code, warehouse = item_key.split("_", 1)

            for item_row in doc.items:
                if (item_row.item_code == item_code and
                        item_row.s_warehouse == warehouse and
                        not item_row.is_finished_item and
                        not item_row.is_scrap_item):
                    frappe.db.set_value(
                        "Stock Entry Detail",
                        item_row.name,
                        "serial_and_batch_bundle",
                        bundle.name,
                        update_modified=False
                    )

                    updated_rows.append({
                        "row_name": item_row.name,
                        "item_code": item_code,
                        "bundle_name": bundle.name
                    })
                    break

        frappe.db.commit()

        for key, batch_data in consumed_batches.items():
            work_order.append("manufacture_khattab_a_01_a", {
                "batch_no_a": batch_data["batch_no"],
                "qty_a": batch_data["consumed_qty"],
                "warehouse_a": batch_data["warehouse"],
                "naming_series_a": batch_data["naming_series"],
                "source_stock_entry": doc.name
            })

        rows_to_keep = []
        rows_removed = 0
        rows_updated = 0

        for row in work_order.material_transfer_for_manufacture_khattab_a_01_a:
            batch_no = row.batch_no_a
            warehouse = row.warehouse_a
            qty = row.qty_a

            try:
                qty = float(qty)
            except (ValueError, TypeError):
                rows_to_keep.append(row)
                continue

            item_code = frappe.db.get_value("Batch", batch_no, "item")

            if not item_code:
                rows_to_keep.append(row)
                continue

            consumed_key = f"{batch_no}_{warehouse}_{item_code}"

            if consumed_key in consumed_batches:
                consumed_qty = consumed_batches[consumed_key]["consumed_qty"]

                if qty > consumed_qty:
                    row.qty_a = qty - consumed_qty
                    rows_to_keep.append(row)
                    rows_updated += 1
                else:
                    rows_removed += 1
            else:
                rows_to_keep.append(row)

        work_order.material_transfer_for_manufacture_khattab_a_01_a = []

        for row_data in rows_to_keep:
            work_order.append("material_transfer_for_manufacture_khattab_a_01_a", {
                "batch_no_a": row_data.batch_no_a,
                "qty_a": row_data.qty_a,
                "warehouse_a": row_data.warehouse_a,
                "naming_series_a": row_data.naming_series_a
            })

        work_order.flags.ignore_permissions = True
        work_order.flags.ignore_validate_update_after_submit = True
        work_order.save(ignore_permissions=True)

        # frappe.msgprint(
        #     _("<b>تم بنجاح:</b><br>"
        #       "✓ إنشاء {0} Serial and Batch Bundle من نوع Outward<br>"
        #       "✓ تحديث {1} صف في جدول الأصناف<br>"
        #       "✓ نقل {2} batch(es) إلى جدول Manufacture<br>"
        #       "✓ حذف {3} صف من جدول Material Transfer<br>"
        #       "✓ تحديث {4} صف في جدول Material Transfer<br>"
        #       "→ الصفوف المتبقية: {5}").format(
        #         bundles_created,
        #         len(updated_rows),
        #         len(consumed_batches),
        #         rows_removed,
        #         rows_updated,
        #         len(rows_to_keep)
        #     ),
        #     alert=True,
        #     indicator="green",
        #     title="عملية التصنيع"
        # )



        # Serial and Batch Bundle
        found_bundles = frappe.get_all(
            "Serial and Batch Bundle",
            filters={
                "voucher_type": "Stock Entry",
                "voucher_no": doc.name
            },
            fields=["name", "item_code", "warehouse"]
        )

        bundles_found_and_attached = 0

        for b in found_bundles:
            b_name = b.get("name")
            b_item = b.get("item_code")
            b_wh = b.get("warehouse")

            for item_row in doc.items:
                if (item_row.item_code == b_item and
                        item_row.s_warehouse == b_wh and
                        not item_row.is_finished_item and
                        not item_row.is_scrap_item):

                    if not item_row.serial_and_batch_bundle:
                        frappe.db.set_value(
                            "Stock Entry Detail",
                            item_row.name,
                            "serial_and_batch_bundle",
                            b_name,
                            update_modified=False
                        )
                        updated_rows.append({
                            "row_name": item_row.name,
                            "item_code": item_row.item_code,
                            "bundle_name": b_name,
                            "source": "existing_voucher_qayd_makhzoun"
                        })
                        bundles_found_and_attached += 1

        frappe.db.commit()



        return {
            "success": True,
            "bundles_created": bundles_created,
            "updated_rows": updated_rows,
            "message": "Bundles created and attached successfully"
        }

    except Exception as e:
        frappe.log_error(
            message=frappe.get_traceback(),
            title=f"Error in Manufacture Process for Stock Entry {doc.name}"
        )
        frappe.throw(
            _("حدث خطأ أثناء معالجة التصنيع: {0}").format(str(e))
        )
        return {"success": False, "message": str(e)}







# =======  END  Manufacture  "Stock Entry" Update "manufacture_khattab_a_01_a"  ==========
# ========================================================================
# ========================================================================



# ========================================================================
# ========================================================================



# ========================================================================
# ========================================================================
# =====  START "Stock Entry" (Manufacture) is cancelled or deleted Return consumed batches to material_transfer_for_manufacture_khattab_a_01_a =======





@frappe.whitelist()
def return_batches_on_cancel(doc, method=None):
    """
    When Stock Entry (Manufacture) is cancelled or deleted:
    1. Return ONLY batches consumed by this Stock Entry (based on source_stock_entry)
       from manufacture_khattab_a_01_a to material_transfer_for_manufacture_khattab_a_01_a
    2. Remove only those restored entries from manufacture_khattab_a_01_a
    """

    is_app_active = frappe.db.get_single_value("activating_settings_omsteel_test_001_application",
                                               "activating_material_transfer_for_manufacture_in_work_order")

    if not is_app_active:
        return {"success": True, "message": "Feature deactivated — skipping bundle creation"}


    if isinstance(doc, str):
        doc = frappe.get_doc("Stock Entry", doc)

    if doc.stock_entry_type != "Manufacture":
        return

    if not doc.work_order:
        return

    try:
        work_order = frappe.get_doc("Work Order", doc.work_order)

        rows_to_restore = [
            row for row in work_order.manufacture_khattab_a_01_a
            if getattr(row, "source_stock_entry", None) == doc.name
        ]

        if not rows_to_restore:
            frappe.msgprint(
                _("لا توجد بيانات batches مرتبطة بهذا المستند لإرجاعها."),
                indicator="orange"
            )
            return

        restored_count = 0

        # 🧩
        for row in rows_to_restore:
            work_order.append("material_transfer_for_manufacture_khattab_a_01_a", {
                "batch_no_a": row.batch_no_a,
                "qty_a": row.qty_a,
                "warehouse_a": row.warehouse_a,
                "naming_series_a": row.naming_series_a
            })
            restored_count += 1

        work_order.manufacture_khattab_a_01_a = [
            row for row in work_order.manufacture_khattab_a_01_a
            if getattr(row, "source_stock_entry", None) != doc.name
        ]

        work_order.flags.ignore_permissions = True
        work_order.flags.ignore_validate_update_after_submit = True
        work_order.save(ignore_permissions=True)
        frappe.db.commit()

        frappe.msgprint(
            _("<b>تمت العملية بنجاح:</b><br>"
              "✓ تم إرجاع {0} Batch مرتبطة بالمستند {1} إلى جدول النقل.<br>"
              "✓ وتم حذفها من جدول التصنيع.").format(restored_count, doc.name),
            indicator="green",
            alert=True
        )

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), f"Error returning batches on cancel for {doc.name}")
        frappe.throw(_("حدث خطأ أثناء إعادة البيانات: {0}").format(str(e)))





# =====  END  "Stock Entry" (Manufacture) is cancelled or deleted Return consumed batches to material_transfer_for_manufacture_khattab_a_01_a  =======
# ========================================================================
# ========================================================================






# ========================================================================
# ========================================================================



# ========================================================================
# ========================================================================





# # ========================================================================
# # ========================================================================
# # =====  START  Sales Order Price Fetcher for Delivery Notes  =======
#
#
#
#
# @frappe.whitelist()
# def get_last_sales_order_rate(item_code, customer=None):
#     """Return latest rate from Sales Order Item for specific customer and item"""
#
#     is_app_active = frappe.db.get_single_value("activating_price_from_so_to_delivery_note",
#                                                "activating_the_price_from_the_so_to_delivery_note")
#
#     if not is_app_active:
#         return {"success": True, "message": "Feature deactivated — skipping bundle creation"}
#
#     if not is_app_active:
#         return
#
#
#     if not item_code:
#         return None
#
#     query = """
#         SELECT soi.rate
#         FROM `tabSales Order Item` soi
#         INNER JOIN `tabSales Order` so ON soi.parent = so.name
#         WHERE soi.item_code = %(item_code)s
#         AND so.docstatus = 1
#     """
#
#     params = {"item_code": item_code}
#
#     if customer:
#         query += " AND so.customer = %(customer)s"
#         params["customer"] = customer
#
#     query += """
#         ORDER BY so.transaction_date DESC, so.creation DESC
#         LIMIT 1
#     """
#
#     result = frappe.db.sql(query, params, as_dict=True)
#
#     if result and len(result) > 0:
#         return result[0].rate
#
#     return None
#
#
#
#
#
# # =====  END   Sales Order Price Fetcher for Delivery Notes =======
# # ========================================================================
# # ========================================================================






# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================
# =====  START   Retrieve Qty To Manufacture From Work Order document "split_manufacturing_qty_based_on_selection" =======






@frappe.whitelist()
def update_stock_entry_items_v2(doc, method=None):
    """
        Stock Entry (Manufacture) - Split Qty :
        - split_manufacturing_qty_based_on_selection - Alert
        - Finished + Scrap + Raw Materials - BOM (items.qty + scrap_items.stock_qty) - bom.quantity
        - Split <= calculate_difference_qty_a_010 - Work Order
        - Work Order update:
            calculate_difference_qty_a_010 = calculate_difference_qty_a_010 - split
            split_manufacturing_qty_based_on_selection = 0
    """
    # -------------------------
    # Load Stock Entry
    # -------------------------
    manual_call = False
    if isinstance(doc, str):
        doc = frappe.get_doc("Stock Entry", doc)
        manual_call = True

    if doc.stock_entry_type != "Manufacture":
        return

    if doc.docstatus != 0:
        frappe.throw("لا يمكن التعديل على Stock Entry بعد Submit.")

    if not doc.work_order:
        frappe.throw("Work Order غير موجود في Stock Entry")

    if not doc.bom_no:
        frappe.throw("BOM No غير موجود في Stock Entry")

    # -------------------------
    # bom_check
    # -------------------------
    bom_check_info = flt(frappe.db.get_value("Stock Entry", doc.name, "bom_check") or 0)
    if bom_check_info != 0:
        return

    # -------------------------
    # Load Work Order + Split input qty
    # -------------------------
    wo = frappe.get_doc("Work Order", doc.work_order)

    split_selection = flt(getattr(wo, "split_manufacturing_qty_based_on_selection", 0))
    diff_qty = flt(getattr(wo, "calculate_difference_qty_a_010", 0))

    # split_input_qty = RM_Qty /Separated Qty
    split_input_qty = split_selection if split_selection > 0 else diff_qty

    if split_input_qty <= 0:
        frappe.throw("لا يوجد Split Qty (ولا calculate_difference_qty_a_010) أكبر من صفر في أمر الشغل.")

    # Warehouses
    fg_warehouse = getattr(wo, "fg_warehouse", None)
    wip_warehouse = getattr(wo, "wip_warehouse", None)
    scrap_warehouse = getattr(wo, "scrap_warehouse", None)

    # # (2) calculate_difference_qty_a_010
    # if split_selection > diff_qty:
    #     frappe.throw(
    #         f"لا يمكن أن تتعدى قيمة Split ({split_selection}) قيمة calculate_difference_qty_a_010 ({diff_qty}) في أمر الشغل."
    #     )

    # -------------------------
    # Load BOM
    # -------------------------
    bom = frappe.get_doc("BOM", doc.bom_no)
    bom_fg_qty = flt(bom.quantity) or 1.0
    bom_total_cost = flt(getattr(bom, "total_cost", 0))

    # --------------------------

    # # Price to FG
    # fg_unit_cost = (bom_total_cost / bom_fg_qty) if bom_fg_qty else 0

    receipt_rate = flt(getattr(bom, "total_cost", 0))
    if receipt_rate <= 0:
        frappe.throw(f"BOM.total_cost = {receipt_rate}. لازم تعمل Update Cost للـ BOM.")

    # --------------------------

    # -------------------------
    # Determine "basis raw item" (WO Required Items)
    # -------------------------
    basis_item_code = None
    if getattr(wo, "required_items", None):
        basis_item_code = wo.required_items[0].item_code

    if not basis_item_code:
        frappe.throw("لا يوجد Required Items في أمر الشغل لتحديد خام الأساس.")

    basis_bom_qty = flt(
        frappe.db.get_value("BOM Item", {"parent": doc.bom_no, "item_code": basis_item_code}, "qty") or 0
    )
    if basis_bom_qty <= 0:
        frappe.throw(f"خام الأساس {basis_item_code} غير موجود في BOM Items أو كميته = 0.")

    factor = split_input_qty / basis_bom_qty

    # -------------------------
    # Helpers UOM / CF
    # -------------------------
    def get_stock_uom_and_cf(item_code, uom):
        stock_uom = frappe.db.get_value("Item", item_code, "stock_uom")
        if not stock_uom:
            frappe.throw(f"Stock UOM غير موجود للصنف: {item_code}")

        if not uom:
            uom = stock_uom

        if uom == stock_uom:
            return stock_uom, 1.0

        cf = flt(
            frappe.db.get_value(
                "UOM Conversion Detail",
                {"parent": item_code, "uom": uom},
                "conversion_factor",
            ) or 0
        )
        if not cf:
            frappe.throw(f"Conversion Factor غير معرف للصنف {item_code} للوحدة {uom} (Stock UOM: {stock_uom})")
        return stock_uom, cf

    def append_row(row):
        stock_uom, cf = get_stock_uom_and_cf(row["item_code"], row.get("uom"))
        row["stock_uom"] = stock_uom
        row["conversion_factor"] = cf
        row["transfer_qty"] = flt(row.get("qty")) * cf
        doc.append("items", row)

    # =========================================================
    # Rebuild items from BOM (Finished + Scrap + Raw)
    # =========================================================
    doc.set("items", [])

    # A) Finished Item qty from BOM based on factor
    finished_qty = bom_fg_qty * factor

    append_row({
        "item_code": bom.item,
        "item_name": getattr(bom, "item_name", None),
        "qty": finished_qty,
        "uom": getattr(bom, "uom", None),
        "is_finished_item": 1,
        "is_scrap_item": 0,
        "t_warehouse": fg_warehouse,
        "basic_rate": receipt_rate,
        "valuation_rate": receipt_rate,
        "basic_amount": receipt_rate * finished_qty,
        "amount": receipt_rate * finished_qty,
        "bom_no": doc.bom_no,
    })

    # B) Scrap from BOM Scrap Item
    for s in (getattr(bom, "scrap_items", []) or []):
        scrap_qty = flt(s.stock_qty) * factor
        if scrap_qty <= 0:
            continue

        scrap_rate = flt(getattr(s, "rate", 0)) or receipt_rate

        append_row({
            "item_code": s.item_code,
            "item_name": s.item_name,
            "qty": scrap_qty,
            "uom": getattr(s, "stock_uom", None) or getattr(s, "uom", None),
            "is_finished_item": 0,
            "is_scrap_item": 1,
            "s_warehouse": wip_warehouse,
            "t_warehouse": scrap_warehouse,
            "basic_rate": scrap_rate,
            "valuation_rate": scrap_rate,
            "basic_amount": scrap_rate * scrap_qty,
            "amount": scrap_rate * scrap_qty,
            "bom_no": doc.bom_no,
        })

    # C) Raw Materials from BOM Item
    for bi in (getattr(bom, "items", []) or []):
        rm_qty = flt(bi.qty) * factor
        if rm_qty <= 0:
            continue

        rm_rate = flt(getattr(bi, "rate", 0))
        if not rm_rate:
            rm_rate = flt(frappe.db.get_value("Item", bi.item_code, "valuation_rate") or 0) or fg_unit_cost

        append_row({
            "item_code": bi.item_code,
            "item_name": bi.item_name,
            "qty": rm_qty,
            "uom": getattr(bi, "uom", None),
            "is_finished_item": 0,
            "is_scrap_item": 0,
            "s_warehouse": wip_warehouse,
            "basic_rate": rm_rate,
            "valuation_rate": rm_rate,
            "basic_amount": rm_rate * rm_qty,
            "amount": rm_rate * rm_qty,
            "bom_no": doc.bom_no,
        })

    doc.bom_check = 1

    # =========================================================
    # Update Work Order fields
    # (split_input_qty)
    # =========================================================
    frappe.db.sql(
        """
        UPDATE `tabWork Order`
        SET
            calculate_difference_qty_a_010 = GREATEST(IFNULL(calculate_difference_qty_a_010, 0) - %(split)s, 0),
            split_manufacturing_qty_based_on_selection = 0,
            modified = NOW(),
            modified_by = %(user)s
        WHERE name = %(wo)s
        """,
        {"split": split_input_qty, "user": frappe.session.user, "wo": wo.name},
    )

    if manual_call:
        doc.save(ignore_permissions=True)
        frappe.db.commit()

    frappe.msgprint(
        f"Updated from BOM. split_input_qty={split_input_qty}, factor={factor}, finished_qty={finished_qty}",
        alert=True
    )













# =====  END  Retrieve Qty To Manufacture From Work Order document "split_manufacturing_qty_based_on_selection" =======
# ========================================================================
# ========================================================================




# ========================================================================
# ========================================================================
# =====  START  Validates and updates the rate for Finished Good (is_finished_item = 1) =======




@frappe.whitelist()
def validate_finished_good_rate(doc, method=None):
    """
    Validates and updates the rate for Finished Good (is_finished_item = 1)
    in a Manufacture Stock Entry based on BOM total_cost.
    """

    if isinstance(doc, str):
        doc = frappe.get_doc("Stock Entry", doc)
    elif isinstance(doc, dict):
        doc = frappe.get_doc(doc)


    if doc.stock_entry_type != "Manufacture":
        return

    if not doc.bom_no:
        return

    if not doc.work_order:
        return

    # ──────────────────────────────────────────────
    # 1) Fetch BOM data (total_cost + quantity)
    # ──────────────────────────────────────────────
    bom_data = frappe.db.get_value(
        "BOM",
        doc.bom_no,
        ["total_cost", "quantity", "item", "standard_deviation_a_001"],
        as_dict=True
    )

    if not bom_data:
        frappe.throw(_("BOM '{0}' not found.").format(doc.bom_no))

    bom_total_cost = bom_data.total_cost
    bom_quantity = bom_data.quantity
    bom_std_dev = bom_data.standard_deviation_a_001

    # ──────────────────────────────────────────────
    # 2) Fetch Work Order quantities
    # ──────────────────────────────────────────────
    wo_data = frappe.db.get_value(
        "Work Order",
        doc.work_order,
        [
            "qty",
            "material_transferred_for_manufacturing",
            "produced_qty",
            "process_loss_qty"
        ],
        as_dict=True
    )

    if not wo_data:
        frappe.throw(_("Work Order '{0}' not found.").format(doc.work_order))

    qty_to_manufacture = wo_data.qty
    material_transferred = wo_data.material_transferred_for_manufacturing
    produced_qty = wo_data.produced_qty
    process_loss_qty = wo_data.process_loss_qty

    # ──────────────────────────────────────────────
    # 3) Calculate Finished Good Quantity
    # ──────────────────────────────────────────────
    total_produced_and_loss = produced_qty + process_loss_qty
    remaining_material = material_transferred - total_produced_and_loss

    if remaining_material > 0:
        if material_transferred != 0:
            calc_fg_qty = bom_quantity * remaining_material
        else:
            calc_fg_qty = bom_quantity * qty_to_manufacture
    else:
        calc_fg_qty = bom_quantity * qty_to_manufacture

    # ──────────────────────────────────────────────
    # 4) Calculate Rate & Amount for Finished Good
    # ──────────────────────────────────────────────
    fg_basic_rate = bom_total_cost
    fg_valuation_rate = bom_total_cost
    fg_basic_amount = bom_total_cost * calc_fg_qty
    fg_amount = bom_total_cost * calc_fg_qty

    # ──────────────────────────────────────────────
    # 5) Update Finished Good row in items table
    # ──────────────────────────────────────────────
    finished_item_found = False

    for item in doc.items:
        if item.is_finished_item == 1:
            finished_item_found = True
            item.qty = calc_fg_qty
            item.basic_rate = fg_basic_rate
            item.valuation_rate = fg_valuation_rate
            item.basic_amount = fg_basic_amount
            item.amount = fg_amount
            item.standard_deviation_a_020 = bom_std_dev
            break

    if not finished_item_found:
        frappe.msgprint(
            _("No Finished Good item (is_finished_item=1) found in Stock Entry."),
            alert=True
        )

    frappe.msgprint(_("Finished Good rate updated successfully."), alert=True)




# =====  END  Validates and updates the rate for Finished Good (is_finished_item = 1) =======
# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================












# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================





# ========================================================================
# ========================================================================



















# ========================================================================
# ========================================================================









# ========================================================================
# ========================================================================