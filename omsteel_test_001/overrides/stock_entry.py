import frappe
from erpnext.stock.doctype.stock_entry.stock_entry import StockEntry as BaseStockEntry

from frappe import _
from frappe.utils import flt



# from erpnext.stock.stock_ledger import NegativeStockError, get_previous_sle, get_valuation_rate
import erpnext



class CustomStockEntry(BaseStockEntry):
    # pass
    def validate_finished_goods(self):
        pass

    def update_transferred_qty(self):
        pass







    #  --------------------------------------------------------------
    #  --------------------------------------------------------------
    #  --------------------------------------------------------------

    def validate(self):
        self.pro_doc = frappe._dict()
        if self.work_order:
            self.pro_doc = frappe.get_doc("Work Order", self.work_order)

        self.validate_duplicate_serial_and_batch_bundle("items")
        self.validate_posting_time()
        self.validate_purpose()
        self.validate_item()
        self.validate_customer_provided_item()
        self.set_transfer_qty()
        self.validate_uom_is_integer("uom", "qty")
        self.validate_uom_is_integer("stock_uom", "transfer_qty")
        self.validate_warehouse()
        self.validate_work_order()
        self.validate_bom()
        self.set_process_loss_qty()
        self.validate_purchase_order()

        if self.purpose in ("Manufacture", "Repack"):
            self.mark_finished_and_scrap_items()
            # Skip finished goods validation
            # if not self.job_card:
            #     self.validate_finished_goods()
            # else:
            #     self.validate_job_card_fg_item()

        self.validate_with_material_request()
        self.validate_batch()
        self.validate_inspection()
        self.validate_difference_account()
        self.set_job_card_data()
        self.validate_job_card_item()
        self.set_purpose_for_stock_entry()
        self.clean_serial_nos()

        if not self.from_bom:
            self.fg_completed_qty = 0.0

        self.make_serial_and_batch_bundle_for_outward()
        self.validate_serialized_batch()
        self.calculate_rate_and_amount()
        self.validate_putaway_capacity()
        self.validate_component_and_quantities()

        if self.get("purpose") != "Manufacture":
            self.reset_default_field_value("from_warehouse", "items", "s_warehouse")
            self.reset_default_field_value("to_warehouse", "items", "t_warehouse")


    #  --------------------------------------------------------------
    #  --------------------------------------------------------------
    #  --------------------------------------------------------------






    # def calculate_rate_and_amount(self, reset_outgoing_rate=True, raise_error_if_no_rate=True):
    #     pass
    #     # self.set_basic_rate(reset_outgoing_rate, raise_error_if_no_rate)
    #     # self.distribute_additional_costs()
    #     # self.update_valuation_rate()
    #     # self.set_total_incoming_outgoing_value()
    #     # self.set_total_amount()




    # def update_work_order(self):
    #     pass


    # def set_basic_rate(self, reset_outgoing_rate=True, raise_error_if_no_rate=True):
    #     """
    #     Set rate for outgoing, scrapped, and finished items based on BOM rates.
    #     """
    #     outgoing_items_cost = self.set_rate_for_outgoing_items(reset_outgoing_rate, raise_error_if_no_rate)
    #     finished_item_qty = sum(d.transfer_qty for d in self.items if d.is_finished_item)
    #
    #     items = []
    #     bom_no = self.bom_no
    #
    #     bom_item_detail = frappe.get_all(
    #         "BOM Item",
    #         filters={"parent": bom_no},
    #         fields=["item_code", "rate"],
    #     )
    #
    #     bom_rates = {item['item_code']: item['rate'] for item in bom_item_detail}
    #
    #     for d in self.get("items"):
    #         if d.s_warehouse or d.set_basic_rate_manually:
    #             continue
    #
    #         if d.allow_zero_valuation_rate:
    #             d.basic_rate = 0.0
    #             items.append(d.item_code)
    #
    #         elif d.is_finished_item:
    #             if self.purpose == "Manufacture":
    #                 d.basic_rate = self.get_basic_rate_for_manufactured_item(
    #                     finished_item_qty, outgoing_items_cost
    #                 )
    #             elif self.purpose == "Repack":
    #                 d.basic_rate = self.get_basic_rate_for_repacked_items(d.transfer_qty, outgoing_items_cost)
    #
    #         if d.item_code in bom_rates:
    #             d.basic_rate = bom_rates[d.item_code]
    #
    #         if not d.basic_rate and not d.allow_zero_valuation_rate:
    #             if self.is_new():
    #                 raise_error_if_no_rate = False
    #
    #             d.basic_rate = get_valuation_rate(
    #                 d.item_code,
    #                 d.t_warehouse,
    #                 self.doctype,
    #                 self.name,
    #                 d.allow_zero_valuation_rate,
    #                 currency=erpnext.get_company_currency(self.company),
    #                 company=self.company,
    #                 raise_error_if_no_rate=raise_error_if_no_rate,
    #                 batch_no=d.batch_no,
    #                 serial_and_batch_bundle=d.serial_and_batch_bundle,
    #             )
    #
    #         d.basic_rate = flt(d.basic_rate)
    #         d.basic_amount = flt(flt(d.transfer_qty) * flt(d.basic_rate), d.precision("basic_amount"))
    #
    #     if items:
    #         message = ""
    #
    #         if len(items) > 1:
    #             message = _(
    #                 "Items rate has been updated to zero as Allow Zero Valuation Rate is checked for the following items: {0}"
    #             ).format(", ".join(frappe.bold(item) for item in items))
    #         else:
    #             message = _(
    #                 "Item rate has been updated to zero as Allow Zero Valuation Rate is checked for item {0}"
    #             ).format(frappe.bold(items[0]))
    #
    #         frappe.msgprint(message, alert=True)


    # #  ==============================================================
    # #  ==============================================================
    #
    # # def update_valuation_rate(self):
    # #     pass
    # # ------------------------------------------------------------



    def update_valuation_rate(self, reset_outgoing_rate=True):
        for d in self.get("items"):
            if not reset_outgoing_rate and d.s_warehouse:
                continue

            if d.transfer_qty:
                d.amount = flt(
                    # flt(flt(d.basic_amount) + flt(d.additional_cost) + flt(d.landed_cost_voucher_amount)),
                    flt(flt(d.basic_amount) + flt(d.additional_cost)),
                    d.precision("amount"),
                )
                # Do not round off valuation rate to avoid precision loss
                d.valuation_rate = flt(d.basic_rate) + (
                    # flt(flt(d.additional_cost) + flt(d.landed_cost_voucher_amount)) / flt(d.transfer_qty)
                        flt(flt(d.additional_cost)) / flt(d.transfer_qty)
                )



    # -------------------------------------------------
    #     # for d in self.get("items"):
    #     #     if d.transfer_qty:
    #     #         d.amount = flt(flt(d.basic_amount) + flt(d.additional_cost), d.precision("amount"))
    #     #         # Do not round off valuation rate to avoid precision loss
    #     #         d.valuation_rate = flt(d.basic_rate) + (flt(d.additional_cost) / flt(d.transfer_qty))


    # def set_basic_rate(self, reset_outgoing_rate=True, raise_error_if_no_rate=True):
    #     """
    #     Set rate for outgoing, scrapped and finished items
    #     """
    #     pass
    #     # # Set rate for outgoing items
    #     # outgoing_items_cost = self.set_rate_for_outgoing_items(reset_outgoing_rate, raise_error_if_no_rate)
    #     # finished_item_qty = sum(d.transfer_qty for d in self.items if d.is_finished_item)
    #     #
    #     # items = []
    #     # # Set basic rate for incoming items
    #     # for d in self.get("items"):
    #     #     if d.s_warehouse or d.set_basic_rate_manually:
    #     #         continue
    #     #
    #     #     if d.allow_zero_valuation_rate:
    #     #         d.basic_rate = 0.0
    #     #         items.append(d.item_code)
    #     #
    #     #     elif d.is_finished_item:
    #     #         if self.purpose == "Manufacture":
    #     #             d.basic_rate = self.get_basic_rate_for_manufactured_item(
    #     #                 finished_item_qty, outgoing_items_cost
    #     #             )
    #     #         elif self.purpose == "Repack":
    #     #             d.basic_rate = self.get_basic_rate_for_repacked_items(d.transfer_qty, outgoing_items_cost)
    #     #
    #     #     if not d.basic_rate and not d.allow_zero_valuation_rate:
    #     #         if self.is_new():
    #     #             raise_error_if_no_rate = False
    #     #
    #     #         d.basic_rate = get_valuation_rate(
    #     #             d.item_code,
    #     #             d.t_warehouse,
    #     #             self.doctype,
    #     #             self.name,
    #     #             d.allow_zero_valuation_rate,
    #     #             currency=erpnext.get_company_currency(self.company),
    #     #             company=self.company,
    #     #             raise_error_if_no_rate=raise_error_if_no_rate,
    #     #             batch_no=d.batch_no,
    #     #             serial_and_batch_bundle=d.serial_and_batch_bundle,
    #     #         )
    #     #
    #     #     # do not round off basic rate to avoid precision loss
    #     #     d.basic_rate = flt(d.basic_rate)
    #     #     d.basic_amount = flt(flt(d.transfer_qty) * flt(d.basic_rate), d.precision("basic_amount"))
    #     #
    #     # if items:
    #     #     message = ""
    #     #
    #     #     if len(items) > 1:
    #     #         message = _(
    #     #             "Items rate has been updated to zero as Allow Zero Valuation Rate is checked for the following items: {0}"
    #     #         ).format(", ".join(frappe.bold(item) for item in items))
    #     #     else:
    #     #         message = _(
    #     #             "Item rate has been updated to zero as Allow Zero Valuation Rate is checked for item {0}"
    #     #         ).format(frappe.bold(items[0]))
    #     #
    #     #     frappe.msgprint(message, alert=True)


