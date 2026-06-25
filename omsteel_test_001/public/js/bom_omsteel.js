

////   ========= -------------------------------- ===================
////   ================================================================
////   ================================================================



//frappe.ui.form.on("Stock Entry", {
//    refresh: function(frm) {
//        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Manufacture' && frm.doc.bom_check === 0) {
////        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Manufacture' && frm.doc.bom_check === 0 || frm.doc.bom_check === 1) {
//            frm.add_custom_button(__('BOM'), function() {
//                frappe.call({
//                    method: "omsteel_test_001.omsteel_test_001.production_items_table.update_stock_entry_items",
//                    args: {
//                        "doc": frm.doc.name,
//                    },
//                    callback: function(response) {
//                        if (response.message) {
//                            frappe.show_alert({
//                                message: __(response.message),
//                                indicator: 'green'
//                            });
//                            frm.reload_doc();
//                            // frm.refresh();
//                        }
//                        frm.reload_doc();
//                    }
//                });
//            }).addClass('btn-warning').css({
//                'color': 'white',
//                'font-weight': 'bold',
//                'background-color': '#274472'
//            });
//        }
//    },
//});


////   ========= -------------------------------- ===================
////   ================================================================
////   ================================================================




////   ========= -------------------------------- ===================
////   ================================================================
////   ================================================================



//frappe.ui.form.on("Stock Entry", {
//    refresh: function(frm) {
//        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Manufacture') {
//            frm.add_custom_button(__('TTT'), function() {
//
//                frappe.call({
//                    method: "omsteel_test_001.omsteel_test_001.production_items_table.create_outward_batch_bundle_for_manufacture",
//                    args: {
//                        doc: frm.doc.name
//                    },
//                    callback: function(r) {
//                        if (!r.exc) {
//                            frappe.show_alert({
//                                message: __('Get batches from Work Order\'s material_transfer table successfully'),
//                                indicator: 'green'
//                            });
//                        }
//
//                        frm.reload_doc();
//                    }
//                });
//
//            }).addClass('btn-warning').css({
//                'color': 'white',
//                'font-weight': 'bold',
//                'background-color': '#274472'
//            });
//        }
//    },
//});




// ==============================================================
// --------------------------------------------------------------
// ==============================================================





frappe.ui.form.on("Stock Entry", {
    refresh: function(frm) {
        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Manufacture' && frm.doc.bom_check === 0) {
            const btn = frm.add_custom_button(__('BOM'), function() {
                btn.prop('disabled', true);

                frappe.call({
                    method: "omsteel_test_001.omsteel_test_001.production_items_table.update_stock_entry_items",
                    args: {
                        "doc": frm.doc.name
                    },
                    callback: function(response) {

                        if (response.message) {
                            frappe.show_alert({
                                message: __(response.message),
                                indicator: 'green'
                            });
                        }


                        frappe.call({
                            method: "omsteel_test_001.omsteel_test_001.production_items_table.create_outward_batch_bundle_for_manufacture",
                            args: {
                                "doc": frm.doc.name
                            },
                            callback: function(r) {
                                if (r.message && r.message.success) {
                                    frappe.show_alert({
                                        message: __('Bundles created: {0}', [r.message.bundles_created]),
                                        indicator: 'green'
                                    });

                                    frm.reload_doc();
                                    // window.location.reload();

                                } else {

                                    const err_msg = (r.message && r.message.error) ? r.message.error : __("Failed to create bundles");
                                    frappe.show_alert({
                                        message: err_msg,
                                        indicator: 'red'
                                    });

                                    console.error("create_outward_batch_bundle_for_manufacture response:", r);
                                }


                                btn.prop('disabled', false);
                            },
                            error: function(err) {
                                console.error("Error creating bundles:", err);
                                frappe.show_alert({ message: __("Error creating bundles"), indicator: 'red' });
                                btn.prop('disabled', false);
                            }
                        });

                    },
                    error: function(err) {
                        console.error("Error updating stock entry items:", err);
                        frappe.show_alert({ message: __("Error updating items"), indicator: 'red' });
                        btn.prop('disabled', false);
                    }
                });
            });

            btn.addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472'
            });
        }
    }
});






////   ========= -------------------------------- ===================
////   ================================================================
////   ================================================================



////   ========= -------------------------------- ===================
////   ================================================================
////   ================================================================
////   ========== Update Rate and Availability =========



//frappe.ui.form.on("Stock Entry", {
//    refresh: function(frm) {
//        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Manufacture' && frm.doc.update_rate === 0) {
//            frm.add_custom_button(__('Update Rate and Availability'), function() {
//                frappe.call({
//                    method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate",
//                    args: {
//                        doc_name: frm.doc.name
//                    },
//                    callback: function(response) {
//                        if (response.message) {
//                            frappe.show_alert({
//                                message: __("Stock and rate updated successfully"),
//                                indicator: 'green'
//                            });
//                            frm.reload_doc();
//                        } else {
//                            frappe.show_alert({
//                                message: __("Error updating stock and rate"),
//                                indicator: 'red'
//                            });
//                        }
//                    }
//                });
////////            }).addClass('btn-warning').css({
//                }, __("After BOM Only")).addClass('btn-warning').css({
//
////                'color': 'black',
////                'font-weight': 'bold',
////                'background-color': 'white',
//                'color': 'white',
//                'font-weight': 'bold',
//                'background-color': '#274472',
//                'margin-top': '15px',
//                'margin-bottom': '12px'
//            });
//
//        }
//    }
//});





////   ========= -------------------------------- ===================
//   ================================================================
//   ================================================================
//   ================================================================
//   =======  Triggered before_submit form is Before submitted (before_submit) ========
//   =======  Triggered validate form is ON submitted (validate) ========




//frappe.ui.form.on('Stock Entry', {
//    before_submit: function (frm) {
////    on_submit: function (frm) {
//        if (frm.doc.stock_entry_type === 'Manufacture') {
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate_is_finished_item",
//                args: {
//                    doc_name: frm.doc.name
//                },
//                callback: function (r) {
//                    if (!r.exc) {
//                        frappe.show_alert({
//                            message: __('Stock and rate updated successfully'),
//                            indicator: 'green'
//                        });
//                        frm.reload_doc();
//                    } else {
//                        frappe.show_alert({
//                            message: __('An error occurred: {0}').format(r.exc),
//                            indicator: 'red'
//                        });
//                    }
//                }
//            });
//        }
//    }
//});





// ============================================================
// ============================================================

//  ===============  Mod a_001 26-1-2025 Line ==> (135) ==================


//// ============================================================
//// ============================================================

frappe.ui.form.on('Stock Entry', {
//    validate: function (frm) {
    after_save: function (frm) {
        if (frm.doc.stock_entry_type === 'Manufacture') {
            frappe.call({
                method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate_standard_valuation_rate",
                args: {
                    doc_name: frm.doc.name
                },
                callback: function (r) {
                    if (!r.exc) {
                        frappe.show_alert({
                            message: __('تم تحديث المخزون والأسعار بنجاح'),
                            indicator: 'blue'
                        });
                        frm.reload_doc();
                    }
//                    else {
//                        frappe.show_alert({
//                            message: __('An error occurred: {0}').format(r.exc),
//                            indicator: 'red'
//                        });
//                    }
                }
            });
        }
    }
});


//// ============================================================
//// ============================================================




frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {
        if (frm.doc.stock_entry_type === 'Manufacture') {
            frm.add_custom_button(__('Recalc'), function() {
                frappe.call({
                    method: "omsteel_test_001.omsteel_test_001.production_items_table.recalc_total_incoming_value",
                    args: {
                        doc_name: frm.doc.name
                    },
                    callback: function(r) {
                        if (!r.exc) {
                            frappe.show_alert({
                                message: __('تم تحديث المخزون والأسعار بنجاح'),
                                indicator: 'green'
                            });
                            frm.reload_doc();
                        }
                    }
                });
            }, __("Actions"));
        }
    }
});





//  ===============  Mod a_002 26-1-2025 Line ==> (200) ===========


frappe.ui.form.on('Stock Entry', {
    after_save: function (frm) {
        if (frm.doc.stock_entry_type === 'Material Transfer for Manufacture') {
            frappe.call({
                method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate_standard_valuation_rate_mtfm",
                args: {
                    doc_name: frm.doc.name
                },
                callback: function (r) {
                    if (!r.exc) {
                        frappe.show_alert({
                            message: __('تم تحديث سعر المواد الخام'),
                            indicator: 'blue'
                        });
                        frm.reload_doc();
                    }
                }
            });
        }
    }
});


// ==============================================








//frappe.ui.form.on('Stock Entry', {
////    validate: function (frm) {
//    after_save: function (frm) {
//        if (frm.doc.stock_entry_type === 'Manufacture') {
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate_standard_valuation_rate",
//                args: {
//                    doc_name: frm.doc.name
//                },
//                callback: function (r) {
//                    if (!r.exc) {
//                        frappe.show_alert({
//                            message: __('Stock and rate updated successfully'),
//                            indicator: 'green'
//                        });
//                        frm.reload_doc();
//                    }
////                    else {
////                        frappe.show_alert({
////                            message: __('An error occurred: {0}').format(r.exc),
////                            indicator: 'red'
////                        });
////                    }
//                }
//            });
//        }
//    }
//});





//frappe.ui.form.on('Stock Entry', {
//    on_submit: function (frm) {
////    before_submit: function (frm) {
//        if (frm.doc.stock_entry_type === 'Manufacture') {
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate_is_finished_item",
////                method: "omsteel_test_001.omsteel_test_001.production_items_table.update_qty_stock_entry_detail_from_transfer_qty",
//                args: {
//                    doc_name: frm.doc.name
////                    docname: frm.doc.name
//                },
//                callback: function (r) {
//                    if (!r.exc) {
//                        frappe.show_alert({
//                            message: __('Stock and rate updated successfully'),
//                            indicator: 'green'
//                        });
//                        frm.reload_doc();
//                    } else {
//                        frappe.show_alert({
//                            message: __('An error occurred: {0}').format(r.exc),
//                            indicator: 'red'
//                        });
//                    }
//                }
//            });
//        }
//    }
//});




//frappe.ui.form.on('Stock Entry', {
//    before_submit: function (frm) {
//        if (frm.doc.stock_entry_type === 'Manufacture') {
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate_standard_valuation_rate",
//                args: {
//                    doc_name: frm.doc.name
//                },
//                callback: function (r) {
//                    if (!r.exc) {
//                        frappe.show_alert({
//                            message: __('Stock and rate updated successfully'),
//                            indicator: 'green'
//                        });
//
//                        frappe.call({
//                            method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate_is_finished_item",
//                            args: {
//                                doc_name: frm.doc.name
//                            },
//                            callback: function (r) {
//                                if (!r.exc) {
//                                    frappe.show_alert({
//                                        message: __('Stock and rate updated successfully'),
//                                        indicator: 'green'
//                                    });
//                                    frm.reload_doc();
//                                } else {
//                                    frappe.show_alert({
//                                        message: __('An error occurred in Stock and rate updated: {0}').format(r.exc),
//                                        indicator: 'red'
//                                    });
//                                }
//                            }
//                        });
//
//                    } else {
//                        frappe.show_alert({
//                            message: __('An error occurred in the first function: {0}').format(r.exc),
//                            indicator: 'red'
//                        });
//                    }
//                }
//            });
//        }
//    }
//});




//   ================================================================
//   ================================================================







//frappe.ui.form.on("Work Order", {
//    refresh: function(frm) {
//        if (frm.doc.docstatus === 0) {
//            frm.add_custom_button(__('Calc'), function() {
//                frappe.call({
//                    method: "omsteel_test_001.omsteel_test_001.production_items_table.mod_qty",
//                    args: {
//                        "doc": frm.doc.name
//                    },
//                    callback: function(response) {
//                        if (response.message) {
//                            frappe.show_alert({
//                                message: __(response.message),
//                                indicator: 'green'
//                            });
//                            frm.reload_doc();
////                             frm.refresh();
//                        }
//                        frm.reload_doc();
////                        frm.refresh();
//                    }
//                });
//            }).addClass('btn-warning').css({
//                'color': 'white',
//                'font-weight': 'bold',
//                'background-color': '#274472'
//            });
//        }
//    },
//});









frappe.ui.form.on("Work Order", {
    refresh: function(frm) {
        if (frm.doc.docstatus === 0) {
            frm.add_custom_button(__('Refresh'), function() {
                frm.reload_doc();
            }).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472'
            });
        }
    },
});








//frappe.ui.form.on("BOM", {
//    quantity: function(frm) {
//        if (frm.doc.docstatus === 0) {
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.calc_qty",
//                args: {
//                    "doc": frm.doc.name
//                },
//                callback: function(response) {
//                    if (response.message) {
//                        frappe.show_alert({
//                            message: __(response.message),
//                            indicator: 'green'
//                        });
//                        frm.refresh_field('calc_qty_a_001');
//                        frm.reload_doc();
//                    }
//                    frm.reload_doc();
//                }
//            });
//        }
//    }
//});




//frappe.ui.form.on("BOM", {
//    quantity: function(frm) {
//           frm.reload_doc();
//    },
//});
//
//
//frappe.ui.form.on("BOM", {
//    calc_qty_a_001: function(frm) {
//           frm.reload_doc();
//    },
//});




frappe.ui.form.on("BOM", {
        refresh: function(frm) {
        if (frm.doc.docstatus === 0) {
            frm.add_custom_button(__('Calculate Qty'), function() {
                frappe.call({
                    method: "omsteel_test_001.omsteel_test_001.production_items_table.calc_qty",
                    args: {
                        "doc_name": frm.doc.name
                    },
                    callback: function(response) {
                        if (response.message) {
                            frappe.show_alert({
                                message: __(response.message),
                                indicator: 'green'
                            });
                            frm.reload_doc();
                            // frm.refresh();
                        }
                        frm.reload_doc();
                    }
                });
            }).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472'
            });

            frm.add_custom_button(__('Changed the Doc Name'), function() {
                frappe.call({
                    method: "omsteel_test_001.omsteel_test_001.production_items_table.changed_the_doc_name",
                    args: {
                        "doc_name": frm.doc.name
                    },
                    callback: function(response) {
                        if (response.message) {
                            frappe.show_alert({
                                message: __(response.message),
                                indicator: 'green'
                            });
                            frm.reload_doc();
//                            frm.refresh();
                        }
                        frm.reload_doc();
                    }
                });
            }).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472'
            });

        }
    },
});









//   ================================================================
//   ================================================================
//   =============  Update Qty from Transfer Qty  ===================



frappe.ui.form.on('Stock Entry', {
//    refresh: function (frm) {
    onload: function (frm) {
    if ((frm.doc.docstatus === 1) && frm.doc.stock_entry_type === 'Manufacture') {
        frm.add_custom_button(__('Update Qty from Transfer Qty'), function () {
            frappe.call({
                method: "omsteel_test_001.omsteel_test_001.production_items_table.update_qty_stock_entry_detail_from_transfer_qty",
                args: {
                    docname: frm.doc.name
                },
                callback: function (r) {
                    if (!r.exc) {
//                        frappe.msgprint(__('Quantities updated successfully'));
                        frappe.show_alert({
                                message: __('Quantities updated successfully'),
                                indicator: 'green'
                            });
                        frm.reload_doc();
                    }
                }
            });
//        }).addClass('btn-warning').css({
        }, __("Update Qty from Transfer Qty")).addClass('btn-warning').css({

                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472',
                'margin-top': '15px',
                'margin-bottom': '8px'

        });
    }
    }
});

//   ================================================================
//   ================================================================
//   =======  Triggered after form is submitted (on_submit) ========


frappe.ui.form.on('Stock Entry', {
    on_submit: function (frm) {
        if (frm.doc.stock_entry_type === 'Manufacture') {
//        if (frm.doc.stock_entry_type === 'Manufacture' && frm.doc.update_valuation_rate_a_010 === 1) {
            frappe.call({
                method: "omsteel_test_001.omsteel_test_001.production_items_table.update_qty_stock_entry_detail_from_transfer_qty",
                args: {
                    docname: frm.doc.name
                },
                callback: function (r) {
                    if (!r.exc) {
                        frappe.show_alert({
                            message: __('Quantities updated successfully'),
                            indicator: 'green'
                        });
                        frm.reload_doc();
                    } else {
                        frappe.show_alert({
                            message: __('An error occurred: {0}').format(r.exc),
                            indicator: 'red'
                        });
                    }
                }
            });
        }
    }
});






//   ================================================================
//   ================================================================














//   ================================================================
//   ================================================================
//   ============= Fetch Qty (Finished Item) & UOM (ربطة) ==================



frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {
        if ((frm.doc.docstatus === 0) && frm.doc.stock_entry_type === 'Manufacture') {
            frm.add_custom_button(__('Update Qty [(Finished Item) & UOM= "ربطة"]]'), function () {
                frappe.confirm(
                    'Are you sure you want to update the quantities of finished items?',
                    function() {
                        frappe.call({
                            method: "omsteel_test_001.omsteel_test_001.production_items_table.update_finished_item_qty_uom",
                            args: {
                                doc: frm.doc.name
                            },
                            callback: function(r) {
                                if (!r.exc) {
                            frappe.show_alert({
                                            message: __('Quantities updated successfully'),
                                            indicator: 'green'
                                        });
                                    frm.reload_doc();
                                }
                            }
                        });
                    }
                );
//            }).addClass('btn-warning').css({
            }, __("Update Qty")).addClass('btn-warning').css({

                    'color': 'white',
                    'font-weight': 'bold',
                    'background-color': '#563627',
                    'margin-top': '15px',
                    'margin-bottom': '8px'

            });
        }
    }
});








//frappe.ui.form.on('Stock Entry', {
//    refresh: function(frm) {
//        if ((frm.doc.docstatus === 0) && frm.doc.stock_entry_type === 'Manufacture') {
//            frm.add_custom_button(__('Updates Valuation Rate'), function () {
//                        frappe.call({
//                            method: "omsteel_test_001.omsteel_test_001.production_items_table.get_stock_and_rate_standard_valuation_rate",
//                            args: {
//                                doc_name: frm.doc.name
//                            },
//                            callback: function(r) {
//                                if (!r.exc) {
//                            frappe.show_alert({
//                                            message: __('Updates Valuation Rate successfully'),
//                                            indicator: 'green'
//                                        });
//                                    frm.reload_doc();
//                                }
//                            }
//                        });
////            }).addClass('btn-warning').css({
//            }, __("Update Qty [(Finished Item) & UOM")).addClass('btn-warning').css({
//
//                    'color': 'white',
//                    'font-weight': 'bold',
//                    'background-color': '#563627',
//                    'margin-top': '15px',
//                    'margin-bottom': '8px'
//
//            });
//        }
//    }
//});








//frappe.ui.form.on('Stock Entry', {
//    on_submit: function(frm) {
//        if (frm.doc.stock_entry_type === 'Manufacture') {
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.update_finished_item_qty_uom",
//                args: {
//                    doc: frm.doc.name
//                },
//                callback: function(r) {
//                    if (!r.exc) {
//                        frappe.show_alert({
//                            message: __('Updated Valuation Rate Successfully'),
//                            indicator: 'green'
//                        });
//                        frm.reload_doc();
//                    }
//                }
//            });
//        }
//    }
//});











//   ================================================================
//   ================================================================











////   ================================================================
////   ================================================================
////   ============= START START Fetch Qty (Finished Item) & UOM (حبة) tie_the_bundle_a_010 ==================
//
//
//
//frappe.ui.form.on('Stock Entry', {
//    refresh: function(frm) {
//        if ((frm.doc.docstatus === 0) && frm.doc.stock_entry_type === 'Manufacture') {
//            frm.add_custom_button(__('Update Qty [(Finished Item) & UOM] "حبة"'), function () {
//                frappe.confirm(
//                    'Are you sure you want to update the quantities of finished items?',
//                    function() {
//                        frappe.call({
//                            method: "omsteel_test_001.omsteel_test_001.production_items_table.update_finished_item_qty_uom_piece",
//                            args: {
//                                doc: frm.doc.name
//                            },
//                            callback: function(r) {
//                                if (!r.exc) {
//                            frappe.show_alert({
//                                            message: __('Quantities updated successfully'),
//                                            indicator: 'green'
//                                        });
//                                    frm.reload_doc();
//                                }
//                            }
//                        });
//                    }
//                );
////            }).addClass('btn-warning').css({
//            }, __("Update Qty [(Finished Item) & UOM 'حبة'")).addClass('btn-warning').css({
//
//                    'color': 'white',
//                    'font-weight': 'bold',
//                    'background-color': '#563627',
//                    'margin-top': '15px',
//                    'margin-bottom': '8px'
//
//            });
//        }
//    }
//});
//
//
//
//
////   ===========  END START Fetch Qty (Finished Item) & UOM (حبة) tie_the_bundle_a_010 ========
////   ================================================================
////   ================================================================












//   ================================================================
//   ================================================================
//   ============= START Fetch Qty (Finished Item) & UOM (حبة) & (Scrap Item) (Production Items Table) & UOM (حبة) tie_the_bundle_a_010 ==================



frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {
        if ((frm.doc.docstatus === 0) && frm.doc.stock_entry_type === 'Manufacture') {
            frm.add_custom_button(__('Update Qty [(Finished Item) & UOM] "حبة"'), function () {
                frappe.confirm(
                    'Are you sure you want to update the quantities of Finished items?',
                    function() {
                        frappe.call({
                            method: "omsteel_test_001.omsteel_test_001.production_items_table.update_finished_item_qty_uom_piece",
                            args: {
                                doc: frm.doc.name
                            },
                            callback: function(r) {
                                if (!r.exc) {
                                    frappe.show_alert({
                                        message: __('Quantities updated successfully'),
                                        indicator: 'green'
                                    });
                                    frm.reload_doc();
                                }
                            }
                        });
                    }
                );
            }, __('Update Qty [(UOM "حبة"')).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#563627',
                'margin-top': '15px',
                'margin-bottom': '8px'
            });


            frm.add_custom_button(__('Update Qty [(Production Items Table & UOM] "حبة"'), function () {
                frappe.confirm(
                    'Are you sure you want to update the quantities of Production Items Table?',
                    function() {
                        frappe.call({
                            method: "omsteel_test_001.omsteel_test_001.production_items_table.update_production_items_qty_uom_piece",
                            args: {
                                doc: frm.doc.name
                            },
                            callback: function(r) {
                                if (!r.exc) {
                                    frappe.show_alert({
                                        message: __('Quantities updated successfully'),
                                        indicator: 'green'
                                    });
                                    frm.reload_doc();

//                                    frm.add_custom_button(__('Update Qty [(Production Items Table & UOM] "حبة"').prop('disabled', true);

//                                    frm.page.get_inner_button(__('Update Qty [(Production Items Table & UOM] "حبة"')).hide();
//                                    frm.page.get_inner_button(__('Update Qty [(UOM "حبة"')).hide();

                                }
                            }
                        });
                    }
                );
            }, __('Update Qty [(UOM "حبة"')).addClass('btn-info').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#004085',
                'margin-top': '15px',
                'margin-bottom': '8px'
            });
        }
    }
});





//   ===========  END Fetch Qty (Finished Item) & UOM (حبة) & (Scrap Item) (Production Items Table) & UOM (حبة) tie_the_bundle_a_010 ========
//   ================================================================
//   ================================================================














//   ================================================================
//   ================================================================
//   =====================   UOM (متر)   ============================
//   ============= START Fetch Qty (Finished Item) & UOM (متر) & (Scrap Item) (Production Items Table) & UOM (متر) tie_the_bundle_a_010 ==================




frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {
        if ((frm.doc.docstatus === 0) && frm.doc.stock_entry_type === 'Manufacture') {
            frm.add_custom_button(__('Update Qty [(Finished Item) & UOM] "متر"'), function () {
                frappe.confirm(
                    'Are you sure you want to update the quantities of Finished items?',
                    function() {
                        frappe.call({
                            method: "omsteel_test_001.omsteel_test_001.production_items_table.update_finished_item_qty_uom_piece_meter",
                            args: {
                                doc: frm.doc.name
                            },
                            callback: function(r) {
                                if (!r.exc) {
                                    frappe.show_alert({
                                        message: __('Quantities updated successfully'),
                                        indicator: 'green'
                                    });
                                    frm.reload_doc();
                                }
                            }
                        });
                    }
                );
            }, __('Update Qty [(UOM "متر"')).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#563627',
                'margin-top': '15px',
                'margin-bottom': '8px'
            });


            frm.add_custom_button(__('Update Qty [(Production Items Table & UOM] "متر"'), function () {
                frappe.confirm(
                    'Are you sure you want to update the quantities of Production Items Table?',
                    function() {
                        frappe.call({
                            method: "omsteel_test_001.omsteel_test_001.production_items_table.update_production_items_qty_uom_piece_meter",
                            args: {
                                doc: frm.doc.name
                            },
                            callback: function(r) {
                                if (!r.exc) {
                                    frappe.show_alert({
                                        message: __('Quantities updated successfully'),
                                        indicator: 'green'
                                    });
                                    frm.reload_doc();

//                                    frm.add_custom_button(__('Update Qty [(Production Items Table & UOM] "متر"').prop('disabled', true);

//                                    frm.page.get_inner_button(__('Update Qty [(Production Items Table & UOM] "متر"')).hide();
//                                    frm.page.get_inner_button(__('Update Qty [(UOM "متر"')).hide();

                                }
                            }
                        });
                    }
                );
            }, __('Update Qty [(UOM "متر"')).addClass('btn-info').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#004085',
                'margin-top': '15px',
                'margin-bottom': '8px'
            });
        }
    }
});





//   ===========  END Fetch Qty (Finished Item) & UOM (متر) & (Scrap Item) (Production Items Table) & UOM (متر) tie_the_bundle_a_010 ========
//   ================================================================
//   ================================================================





















//   ================================================================
//   ================================================================
//   ================================================================
//   ==== START Change Qty in table items ====




frappe.ui.form.on('Stock Entry', {
        refresh: function(frm) {
//        onload: function(frm) {
//        //    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Manufacture' && frm.doc.bom_check === 0) {
        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Manufacture') {
//        if ((frm.doc.docstatus === 0 || frm.doc.docstatus === 1) && frm.doc.stock_entry_type === 'Manufacture') {
            frm.add_custom_button(__('Change Qty'), function() {
                open_item_dialog_bb(frm);
            }).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472'
            });
        }
    }
});



function open_item_dialog_bb(frm) {
    let d = new frappe.ui.Dialog({
        title: 'Select Item and Change Quantity',
        fields: [
            {
                label: 'Item Code',
                fieldname: 'item_code',
                fieldtype: 'Select',
//                options: frm.doc.items.map(item => item.item_code),
                options: getFilteredItemOptions(frm.doc.items),
                reqd: 1
            },
            {
                label: 'Warehouse',
                fieldname: 'warehouse',
                fieldtype: 'Select',
                options: [],
                hidden: 0,
                reqd: 1
            },
            {
                label: 'Idx',
                fieldname: 'idx',
                fieldtype: 'Select',
                options: [],
                hidden: 0,
                reqd: 1
            },
            {
                label: 'Change Qty',
                fieldname: 'change_qty_a_010',
                fieldtype: 'Check',
                hidden: 0,
                read_only: 1,
                options: [],
                reqd: 0
            },
            {
                label: 'Qty',
                fieldname: 'qty',
                fieldtype: 'Float',
//                options: frm.doc.items.map(item => item.qty),
                read_only: 1,
                hidden: 0,
                reqd: 0
            },
            {
                label: 'New Quantity',
                fieldname: 'new_qty',
                fieldtype: 'Float',
                reqd: 1
            }
        ],
        primary_action_label: 'Update Quantity',



    primary_action(values) {
        try {
            // Convert BOM items to JSON string
            let bom_items = JSON.stringify(frm.doc.items);
            let selected_idx = values.idx;
            let selected_item_code = JSON.stringify(values.item_code);

            // Call the server-side method for validation
            frappe.call({
                method: 'omsteel_test_001.omsteel_test_001.production_items_table.validate_qty_in_bom_standard_deviation',
                args: {
                    bom_items: bom_items,
                    selected_idx: selected_idx,
                    selected_item_code: selected_item_code,
                    new_qty: parseFloat(values.new_qty)
                },

                callback: function(r) {
                    if (r.message) {
                        let validation_result = r.message;

                        // Check if the selected item is valid
                        if (validation_result[selected_idx]) {
//                            fetch_quantity_bb(frm, values.item_code, values.warehouse, values.new_qty);
                            fetch_quantity_bb(frm, values.item_code, parseInt(values.idx), values.warehouse, values.new_qty);
//                            // Update the quantity field based on selected item_code and idx
//                            update_qty_field(frm, selected_item_code, selected_idx, d.fields_dict.qty);
                            frappe.show_alert({
                                    message: __('Validation successful.',),
                                    indicator: 'green'
                            });
                            d.hide();
                        } else {
                            frappe.show_alert({
                                    message: __('Quantity validation failed. Please check the BOM quantities.'),
                                    indicator: 'green'
                            });

                            // Optionally, display selected BOM item in JSON format
                            let selected_item = frm.doc.items.find(item => item.idx === parseInt(selected_idx) && item.item_code === values.item_code);
                            if (selected_item) {
                                let selected_item_json = JSON.stringify(selected_item, null, 2);
                                frappe.msgprint(`<pre>${selected_item_json}</pre>`);
                            }
                        }
                    } else {
                        frappe.show_alert({
                                    message: __('No validation result returned from the server.'),
                                    indicator: 'green'
                        });
                    }
                },
                error: function(err) {
                    frappe.show_alert({
                            message: __('Error in server call: {0}', [err]),
                            indicator: 'green'
                    });
                }
            });
        } catch (e) {
            frappe.show_alert({
                        message: __('Error in primary_action function: {0}', [e]),
                        indicator: 'green'
            });
        }
    }



    });

    d.fields_dict.item_code.$input.on('change', function() {
            let selected_item_code = d.get_value('item_code');

            let warehouse_field = d.fields_dict.warehouse;
            let idx_field = d.fields_dict.idx;
            let qty_field = d.fields_dict.qty;


            let selected_idx = d.get_value('idx');
            let change_qty_field = d.fields_dict.change_qty_a_010;


            let items = frm.doc.items.filter(item =>
                item.item_code === selected_item_code && item.idx === selected_idx
            );

            let should_check = items.some(item => item.change_qty_a_010 === 1);
            change_qty_field.set_value(should_check);





            // Fetch warehouses based on the selected item code
            let warehouses = frm.doc.items
                .filter(item => item.item_code === selected_item_code)
                .map(item => item.s_warehouse || item.t_warehouse);

            // Fetch Qty based on the selected item code
            let qty = frm.doc.items
                .filter(item => item.item_code === selected_item_code)
                .map(item => item.qty);

           // Fetch unique idx values based on the selected item code and condition
            let idxs = frm.doc.items
                .filter(item => item.item_code === selected_item_code && item.change_qty_a_010 !== 1)
                .map(item => item.idx);

            // Update warehouse field options
            let unique_warehouses = [...new Set(warehouses)];
            warehouse_field.df.options = unique_warehouses.join('\n');

            // Set default value to the first option if available
            if (unique_warehouses.length > 0) {
                d.set_value('warehouse', unique_warehouses[0]);
            }

            warehouse_field.refresh();

            // Fetch idx based on the selected item code
            let selected_items = frm.doc.items.filter(item => item.item_code === selected_item_code);
            let unique_idxs = [...new Set(selected_items.map(item => item.idx))];

            frappe.show_alert({
                    message: __('Selected Item Code: {0}', [selected_item_code]),
                    indicator: 'green'
            });
            frappe.show_alert({
                message: __('Available idxs: {0}', [unique_idxs]),
                indicator: 'green'
            });

            // Update idx field options
            idx_field.df.options = unique_idxs.join('\n');
            idx_field.refresh();

            if (unique_idxs.length > 0) {
                let default_idx = unique_idxs[0];
                d.set_value('idx', default_idx);

//                let default_idx;
//                if (should_check) {
//                    default_idx = unique_idxs.length > 1 ? unique_idxs[1] : unique_idxs[0];
//                } else {
//                    default_idx = unique_idxs[0];
//                }
//                d.set_value('idx', default_idx);
                frappe.show_alert({
                    message: __('Default idx: {0}', [default_idx]),
                    indicator: 'green'
                });
                // Automatically update the quantity field based on the default idx selected
                update_qty_field(frm, selected_item_code, default_idx, qty_field);
            } else {
                // If no idx is available, clear the qty field
                qty_field.set_value('');
            }
        });

//        // When the idx changes, update the quantity
//        d.fields_dict.idx.$input.on('change', function() {
//            let item_code = d.get_value('item_code');
//            let idx = parseInt(d.get_value('idx'));
//
//            update_qty_field(frm, item_code, idx, d.fields_dict.qty);
//        });




//        // When the idx changes, update the quantity and change_qty_a_010 field
//        d.fields_dict.idx.$input.on('change', function() {
//            let item_code = d.get_value('item_code');
//            let idx = parseInt(d.get_value('idx'));
//
//            update_qty_field(frm, item_code, idx, d.fields_dict.qty);
//            let change_qty_field = d.fields_dict.change_qty_a_010;
//
//            let items = frm.doc.items.filter(item =>
//                item.item_code === item_code && item.idx === idx
//            );
//            let should_check = items.some(item => item.change_qty_a_010 === 1);
//            change_qty_field.set_value(should_check);
//        });

        d.fields_dict.idx.$input.on('change', function() {
            let item_code = d.get_value('item_code');
            let idx = parseInt(d.get_value('idx'));

            update_qty_field(frm, item_code, idx, d.fields_dict.qty);

            let change_qty_field = d.fields_dict.change_qty_a_010;
            let items = frm.doc.items.filter(item =>
                item.item_code === item_code && item.idx === idx
            );
            let should_check = items.some(item => item.change_qty_a_010 === 1);
            change_qty_field.set_value(should_check);

            if (should_check) {
                d.fields_dict.qty.$wrapper.hide();
                d.fields_dict.new_qty.$wrapper.hide();
            } else {
                d.fields_dict.qty.$wrapper.show();
                d.fields_dict.new_qty.$wrapper.show();
            }
        });





    d.show();

}





// Function to dynamically show or hide the idx
function setIdxFieldVisibility(frm, shouldHide) {
    let idxField = frm.fields_dict['idx'];
    idxField.df.hidden = shouldHide ? 1 : 0;
    frm.refresh_field('idx');
}




//// Helper function to get filtered item options
//function getFilteredItemOptions(items) {
//    let filteredItems = items.filter(item => item.is_finished_item || item.is_scrap_item);
//    return filteredItems.map(item => item.item_code).join('\n');
//}


// Helper function to get filtered item options
function getFilteredItemOptions(items) {
    let filteredItems = items.filter(item =>
        (item.is_finished_item || item.is_scrap_item) && item.change_qty_a_010 !== 1
    );
    return filteredItems.map(item => item.item_code).join('\n');
}


//// Update quantity field based on selected item code and idx
//function update_qty_field(frm, item_code, idx, qty_field) {
////    frappe.show_alert({
////        message: __('Updating qty field for item_code: {0} and idx: {1}', [item_code, idx]),
////        indicator: 'red'
////    });
//
//    // Find the item with the specified item_code and idx
//    let item = frm.doc.items.find(item => item.item_code === item_code && item.idx === idx);
//    let qty = item ? item.qty : 0;
//
//    // Update the quantity
//    qty_field.set_value(qty);
//}



//function update_qty_field(frm, item_code, idx, qty_field) {
//    let item = frm.doc.items.find(item => item.item_code === item_code && item.idx === idx);
//
//    if (item) {
//        qty_field.set_value(item.qty);
//    } else {
//        qty_field.set_value('');
//    }
//}



function update_qty_field(frm, item_code, idx, qty_field) {
    let item = frm.doc.items.find(item =>
        item.item_code === item_code &&
        item.idx === idx &&
        item.change_qty_a_010 !== 1
    );

    if (item) {
        qty_field.set_value(item.qty);
//        frm.set_df_property('idx', 'hidden', false);
    } else {
        qty_field.set_value('');
//        frm.set_df_property('idx', 'hidden', true);
    }
}




function fetch_quantity_bb(frm, item_code, idx, warehouse, new_qty) {
    let item = frm.doc.items.find(item => item.item_code === item_code && item.idx === idx);

    if (item) {
        frappe.call({
            method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
            args: {
                item_code: item_code,
                warehouse: warehouse
            },
            callback: function(res) {
                if (res.message) {
                    let total_qty = res.message.reduce((total, batch) => total + batch.batch_qty, 0);

                    // Update the quantity for the specific item in the items table
                    frm.doc.items.forEach(child_item => {
                        if (child_item.item_code === item_code && child_item.idx === idx) {
//                            frappe.msgprint(`Qty Before: ${child_item.qty}`);
//                            frappe.msgprint(`New Qty: ${new_qty}`);
                            child_item.qty = new_qty;
                            child_item.transfer_qty = new_qty;
//                            frappe.msgprint(`Qty After: ${child_item.qty}`);


                            frappe.call({
                                method: "omsteel_test_001.omsteel_test_001.production_items_table.update_stock_entry_detail",
                                args: {
                                    docname: frm.doc.name,
                                    item_code: item_code,
                                    idx: idx,
                                    new_qty: new_qty
                                },

                                callback: function(response) {
                                    if (response.message) {
                                        frappe.show_alert({
                                            message: response.message,
                                            indicator: 'green'
                                        });

                                        frm.refresh_field('items');
//                                        frm.refresh_field('change_qty_a_010');
//                                        frappe.msgprint('This is message 1 ');
                                    }
                                },

                                error: function(error) {
                                    frappe.msgprint(__('Error saving the item: ' + error.message));
                                }
                            });

//                            frappe.msgprint('This is message 2 ');
                            frm.refresh_field('items');
                            frm.reload_doc();
                        }
                    });
                    frm.refresh_field('items');
                } else {
                    frappe.show_alert({
                        message: __('No quantity found for the batch.'),
                        indicator: 'red'
                    });
                }
            },
            error: function(err) {
                frappe.msgprint(__('Error fetching batch quantity: ' + err.message));
            }
        });
    } else {
        frappe.show_alert({
            message: __('Item not found in the document for the given idx.'),
            indicator: 'red'
        });

    }
}










//   ==== END Change Qty in table items ====
//   ================================================================
//   ================================================================














//   ================================================================
//   ================================================================
//   ==== START  Fetch data from items table - A - Select Batch Method ====








frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {

    //    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture' && frm.doc.bom_check === 0) {
//    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture' || frm.doc.stock_entry_type === 'Material Transfer') {
    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture') {
        frm.add_custom_button(__('Select Batch Method'), function() {
            open_item_dialog_aa_0(frm);
        }, __("Fetch Additional Batch")).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472',
                'margin-top': '15px',
                'margin-bottom': '8px'
        });
        }
    }
});



function open_item_dialog_aa_0(frm) {
    let d = new frappe.ui.Dialog({
        title: 'Select Item and Scan Batch Numbers',
        fields: [
            {
                label: 'Item Code',
                fieldname: 'item_code',
                fieldtype: 'Select',
                options: frm.doc.items.map(item => item.item_code),
                reqd: 1
            },
            {
                label: 'Warehouse',
                fieldname: 'warehouse',
                fieldtype: 'Select',
                options: [],
                hidden: 1,
                reqd: 1
            },
            {
                label: 'Scan Batch No',
                fieldname: 'batch_no',
                fieldtype: 'Select',
                options: [],
                hidden: 1,
                reqd: 0
            }
        ],
        primary_action_label: 'Fetch Quantity',
        primary_action(values) {
            fetch_quantity_aa_0(frm, values.item_code, values.warehouse, values.batch_no);
//            fetch_batch_data(values.item_code, values.warehouse, values.batch_no).then(() => {
//                frappe.msgprint(__('Batch data fetched successfully'));
//            }).catch(err => {
//                frappe.msgprint(__('Error fetching batch data: ') + err.message);
//            });
            d.hide();
        }
    });

    d.fields_dict.item_code.$input.on('change', function() {
        let selected_item_code = d.get_value('item_code');
        let warehouse_field = d.fields_dict.warehouse;
        let batch_no_field = d.fields_dict.batch_no;

        // Fetch warehouses based on the selected item code
        let warehouses = frm.doc.items
            .filter(item => item.item_code === selected_item_code)
            .map(item => item.s_warehouse || item.t_warehouse);

        // Update warehouse field options
        let unique_warehouses = [...new Set(warehouses)];
        warehouse_field.df.options = unique_warehouses.join('\n');

        // Set default value to the first option if available
        if (unique_warehouses.length > 0) {
            d.set_value('warehouse', unique_warehouses[0]);
        }

        warehouse_field.refresh();


        // Fetch batch numbers based on the selected item code and warehouse
        fetch_batch_numbers_aa_0(selected_item_code).then(batches => {
            // Format batch options to include batch_id and batch_qty
            let batch_options = batches.map(batch => `${batch.batch_id} (Qty: ${batch.batch_qty})`).join('\n');

            // Update batch_no field options
            batch_no_field.df.options = batch_options;
            batch_no_field.refresh();
        }).catch(err => {
            frappe.msgprint(__('Error fetching batch numbers: ') + err.message);
        });
    });

    d.show();
}

function fetch_batch_numbers_aa_0(item_code) {
    return new Promise((resolve, reject) => {
        frappe.call({
            method: 'omsteel_test_001.omsteel_test_001.production_items_table.fetch_batch_numbers',
            args: {
                item_code: item_code
            },
            callback: function(r) {
                if (r.message) {
                    resolve(r.message);
                } else {
                    resolve([]);
                }
            },
            error: function(err) {
                reject(err);
            }
        });
    });
}

function fetch_batch_data_aa_0(item_code, warehouse, batch_id) {
    frappe.call({
        method: 'omsteel_test_001.omsteel_test_001.production_items_table.get_batch_data',
        args: {
            item_code: item_code,
            warehouse: warehouse,
            batch_id: batch_id
        },
        callback: function(r) {
            if (r.message) {
                // Format the batch data into a string
                let batch_data_str = r.message.map(batch => {
                    return `Name: ${batch.batch_name}, Batch ID: ${batch.batch_id}, Batch Quantity: ${batch.batch_qty}`;
                }).join('\n');

//                // Display the batch data using frappe.msgprint
//                frappe.msgprint({
//                    title: __('Batch Details'),
//                    indicator: 'green',
//                    message: `<pre>${batch_data_str}</pre>`
//                });
            } else {
                frappe.msgprint(__('No batch data found.'));
            }
        },
        error: function(err) {
            frappe.msgprint(__('Error retrieving batch data: ') + err.message);
        }
    });
}

function fetch_quantity_aa_0(frm, item_code, warehouse, batch_no) {
    // Find the item in the items table
    let item = frm.doc.items.find(i => i.item_code === item_code);

    if (item) {
        // Fetch batch and serial number details
        select_batch_and_serial_no_aa_0(frm, item, warehouse, batch_no).then(() => {
            frappe.msgprint(__('Batch and serial number details fetched successfully'));
        }).catch(err => {
            frappe.msgprint(__('Error fetching batch and serial number details: ') + err.message);
        });
    } else {
        frappe.msgprint(__('Item not found in the table'));
    }
}

function select_batch_and_serial_no_aa_0(frm, item, warehouse, batch_no) {
    return new Promise((resolve, reject) => {
        frappe.db.get_value("Item", item.item_code, ["has_batch_no", "has_serial_no"]).then((r) => {
            if (r.message && (r.message.has_batch_no || r.message.has_serial_no)) {
                item.has_serial_no = r.message.has_serial_no;
                item.has_batch_no = r.message.has_batch_no;
                item.type_of_transaction = item.s_warehouse ? "Outward" : "Inward";

                new erpnext.BatchPackageSelectorAA_0(frm, item, (r) => {
                    if (r) {
                        frappe.model.set_value(item.doctype, item.name, {
                            serial_and_batch_bundle: r.name,
                            use_serial_batch_fields: 0,
                            basic_rate: r.avg_rate,
                            qty: Math.abs(r.total_qty) / flt(item.conversion_factor || 1, precision("conversion_factor", item)),
                        });
                        resolve();
                    } else {
                        reject(new Error('Failed to fetch serial and batch package details'));
                    }
                });
            } else {
                reject(new Error('Item does not have batch or serial numbers'));
            }
        }).catch(err => {
            reject(err);
        });
    });
}










// =============  Class  Define the BatchPackageSelector class ================

erpnext.BatchPackageSelectorAA_0 = class BatchPackageSelector {
    constructor(frm, item, callback) {
        this.frm = frm;
        this.item = item;
        this.qty = item.qty;
        this.callback = callback;
        this.bundle = this.item?.is_rejected
            ? this.item.rejected_serial_and_batch_bundle
            : this.item.serial_and_batch_bundle;

        this.make_0();
        this.render_data_0();
    }

    make_0() {
        let label = __("Batch Nos");
        let primary_label = this.bundle ? __("Update") : __("Add");

        primary_label += " " + label;

        this.dialog = new frappe.ui.Dialog({
            title: this.item?.title || primary_label,
            fields: this.get_dialog_fields_0(),
            primary_action_label: primary_label,
            primary_action: () => this.update_bundle_entries_0(),
            secondary_action_label: __("Edit Full Form (*)"),
            secondary_action: () => this.edit_full_form_0(),
        });

        this.dialog.show();
        this.$scan_btn = this.dialog.$wrapper.find(".link-btn");
        this.$scan_btn.css("display", "inline");

        let qty = this.item.stock_qty || this.item.transfer_qty || this.item.qty;

        if (this.item?.is_rejected) {
            qty = this.item.rejected_qty;
        }

        qty = Math.abs(qty);
        if (qty > 0) {
            this.dialog.set_value("qty", qty).then(() => {
                if (this.item.batch_no && !this.item.serial_and_batch_bundle) {
                    this.dialog.set_value("scan_batch_no", this.item.batch_no);
                    frappe.model.set_value(this.item.doctype, this.item.name, "batch_no", "");
                }

                this.dialog.fields_dict.entries.grid.refresh();
            });
        }
    }

    get_dialog_fields_0() {
        let fields = [
            {
                fieldtype: "Link",
                fieldname: "warehouse",
                label: __("Warehouse"),
                options: "Warehouse",
                default: this.get_warehouse(),
                onchange: () => {
                    this.item.warehouse = this.dialog.get_value("warehouse");
                    this.get_auto_data_0();
                },
                get_query: () => {
                    return {
                        filters: {
                            is_group: 0,
                            company: this.frm.doc.company,
                        },
                    };
                },
            },
            {
				fieldtype: "Float",
				fieldname: "qty",
				label: __("Qty to Fetch"),
				onchange: () => this.get_auto_data_0(),
			},
            {
                fieldtype: "Column Break",
            },
            {
                fieldtype: "Data",
                options: "Barcode",
                fieldname: "scan_batch_no",
                label: __("Scan Batch No (=)"),
                onchange: () => this.scan_barcode_data_0(),
            },
            {
                fieldtype: "Section Break",
            },
            {
                fieldname: "entries",
                fieldtype: "Table",
                allow_bulk_edit: true,
                data: [],
                fields: this.get_dialog_table_fields_0(),
            },
        ];

        return fields;
    }

    get_dialog_table_fields_0() {
        return [
            {
                fieldtype: "Link",
                options: "Batch",
                fieldname: "batch_no",
                label: __("Batch No"),
                in_list_view: 1,
                get_query: () => {
                    let is_inward = false;
                    if (
                        (["Purchase Receipt", "Purchase Invoice"].includes(this.frm.doc.doctype) &&
                            !this.frm.doc.is_return) ||
                        (this.frm.doc.doctype === "Stock Entry" &&
                            this.frm.doc.purpose === "Material Receipt")
                    ) {
                        is_inward = true;
                    }

                    return {
                        query: "erpnext.controllers.queries.get_batch_no",
                        filters: {
                            item_code: this.item.item_code,
                            warehouse: this.item.s_warehouse || this.item.t_warehouse || this.item.warehouse,
                            is_inward: is_inward,
                        },
                    };
                },
                onchange: () => {
                    this.fetch_batch_data_aaa();
                },
            },
            {
                fieldtype: "Float",
                fieldname: "qty",
                label: __("Quantity - total"),
                in_list_view: 1,
            },
            {
                fieldtype: "Data",
                fieldname: "name",
                label: __("Name"),
                hidden: 1,
            },
        ];
    }

    fetch_batch_data_aaa_0() {
        const { batch_no, warehouse } = this.dialog.get_values();
        if (batch_no) {
            frappe.call({
                method: 'omsteel_test_001.omsteel_test_001.production_items_table.get_batch_data',
                args: {
                    item_code: this.item.item_code,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                    batch_id: batch_no
                },
                callback: function(r) {
                    if (r.message) {
                        // Format the batch data into a string
                        let batch_data_str = r.message.map(batch => {
                            return `Name: ${batch.batch_name}, Batch ID: ${batch.batch_id}, Batch Quantity: ${batch.batch_qty}`;
                        }).join('\n');

                        // Display the batch data using frappe.msgprint
                        frappe.msgprint({
                            title: __('Batch Details'),
                            indicator: 'green',
                            message: `<pre>${batch_data_str}</pre>`
                        });
                    } else {
                        frappe.msgprint(__('No batch data found.'));
                    }
                },
                error: function(err) {
                    frappe.msgprint(__('Error retrieving batch data: ') + err.message);
                }
            });
        }
    }

    get_auto_data_0() {
        let { qty, based_on } = this.dialog.get_values();

        if (this.item.serial_and_batch_bundle || this.item.rejected_serial_and_batch_bundle) {
            if (this.qty && qty === Math.abs(this.qty)) {
                return;
            }
        }

        if (this.item.batch_no) {
            return;
        }

        if (!based_on) {
            based_on = "FIFO";
        }

        if (qty) {
            frappe.call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_auto_data",
                args: {
                    item_code: this.item.item_code,
                    warehouse: this.item.warehouse || this.item.s_warehouse,
                    has_batch_no: this.item.has_batch_no,
                    qty: qty,
                    based_on: based_on,
                },
                callback: (r) => {
                    if (r.message) {
                        this.dialog.fields_dict.entries.df.data = r.message;
                        this.dialog.fields_dict.entries.grid.refresh();
                    }
                },
            });
        }
    }





    scan_barcode_data_0() {
    const { scan_batch_no } = this.dialog.get_values();

        if (scan_batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.is_serial_batch_no_exists",
                args: {
                    item_code: this.item.item_code,
                    type_of_transaction: this.item.type_of_transaction,
                    batch_no: scan_batch_no,
                },
                callback: (r) => {
//                    this.update_batch_no();
                    this.update_batch_no_bb_0();
//                    this.fetch_batch_qty(scan_batch_no, warehouse);
                },
            });
        }
    }

    fetch_batch_qty_0(batch_no, warehouse) {
        frappe.call({
            method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
            args: {
                batch_no: batch_no,
                warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
            },
            callback: (res) => {
                if (res.message) {
                    let batch_qty = res.message;
                    let entries = this.dialog.fields_dict.entries.df.data;
                    let existing_entry = entries.find((entry) => entry.batch_no === batch_no);

                    if (existing_entry) {
                        existing_entry.qty = batch_qty;
                    } else {
                        entries.push({
                            batch_no: batch_no,
                            qty: batch_qty,
                        });
                    }

                    this.dialog.fields_dict.entries.grid.refresh();
                    this.dialog.fields_dict.scan_batch_no.set_value("");
                } else {
                    frappe.msgprint(__('No quantity found for the batch.'));
                }
            },
        });
    }

    update_batch_no_bb_0() {
        const { scan_batch_no, warehouse } = this.dialog.get_values();

        if (scan_batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
                args: {
                    batch_no: scan_batch_no,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                },
                callback: (res) => {
                    if (res.message) {
                        let batch_qty = res.message;
                        let entries = this.dialog.fields_dict.entries.df.data;
                        let existing_entry = entries.find((entry) => entry.batch_no === scan_batch_no);

                        if (existing_entry) {
                            existing_entry.qty += batch_qty;
                        } else {
                            entries.push({
                                batch_no: scan_batch_no,
                                qty: batch_qty,
                            });
                        }

                        this.dialog.fields_dict.entries.grid.refresh();
                        this.dialog.fields_dict.scan_batch_no.set_value("");
                    } else {
                        frappe.msgprint(__('No quantity found for the batch.'));
                    }
                },
            });
        }
    }



//    scan_barcode_data() {
//        const { scan_batch_no } = this.dialog.get_values();
//
//        if (scan_batch_no) {
//            frappe.call({
//                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.is_serial_batch_no_exists",
//                args: {
//                    item_code: this.item.item_code,
//                    type_of_transaction: this.item.type_of_transaction,
//                    batch_no: scan_batch_no,
//                },
//                callback: (r) => {
//                    this.update_batch_no();
//                },
//            });
//        }
//    }

    update_batch_no_0() {
        const { scan_batch_no } = this.dialog.get_values();

        if (scan_batch_no) {
            let existing_row = this.dialog.fields_dict.entries.df.data.filter((d) => {
                if (d.batch_no === scan_batch_no) {
                    return d;
                }
            });

            if (existing_row?.length) {
                existing_row[0].qty += 1;
            } else {
                this.dialog.fields_dict.entries.df.data.push({
                    batch_no: scan_batch_no,
                    qty: 1,
                });
            }

            this.dialog.fields_dict.scan_batch_no.set_value("");
        }

        this.dialog.fields_dict.entries.grid.refresh();
    }

    update_bundle_entries_0() {
        let entries = this.dialog.get_values().entries;
        let warehouse = this.dialog.get_value("warehouse");

        if ((entries && !entries.length) || !entries) {
            frappe.throw(__("Please add at least one Batch No"));
        }

        if (!warehouse) {
            frappe.throw(__("Please select a Warehouse"));
        }

        frappe
            .call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.add_serial_batch_ledgers",
                args: {
                    entries: entries,
                    child_row: this.item,
                    doc: this.frm.doc,
                    warehouse: warehouse,
                },
            })
            .then((r) => {
                this.callback && this.callback(r.message);
                this.frm.save();
                this.dialog.hide();
            });
    }

    edit_full_form_0() {
        let bundle_id = this.item.serial_and_batch_bundle;
        if (!bundle_id) {
            let _new = frappe.model.get_new_doc("Serial and Batch Bundle", null, null, true);

            _new.item_code = this.item.item_code;
            _new.warehouse = this.get_warehouse();
            _new.has_batch_no = this.item.has_batch_no;
            _new.type_of_transaction = this.item.type_of_transaction;
            _new.company = this.frm.doc.company;
            _new.voucher_type = this.frm.doc.doctype;
            bundle_id = _new.name;
        }

        frappe.set_route("Form", "Serial and Batch Bundle", bundle_id);
        this.dialog.hide();
    }

    get_warehouse() {
        return this.item?.type_of_transaction === "Outward"
            ? this.item.warehouse || this.item.s_warehouse
            : this.item.warehouse || this.item.t_warehouse;
    }

    render_data_0() {
        if (this.bundle || this.frm.doc.is_return) {
            frappe
                .call({
                    method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_serial_batch_ledgers",
                    args: {
                        item_code: this.item.item_code,
                        name: this.bundle,
                        voucher_no: !this.frm.is_new() ? this.item.parent : "",
                        child_row: this.frm.doc.is_return ? this.item : "",
                    },
                })
                .then((r) => {
                    if (r.message) {
                        this.set_data_0(r.message);
                    }
                });
        }
    }

    set_data_0(data) {
        data.forEach((d) => {
            d.qty = Math.abs(d.qty);
            d.name = d.child_row || d.name;
            this.dialog.fields_dict.entries.df.data.push(d);
        });

        this.dialog.fields_dict.entries.grid.refresh();
    }

    fetch_batch_qty_0() {
        const { batch_no, warehouse } = this.dialog.get_values();
        if (batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
                args: {
                    batch_no: batch_no,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                },
                callback: (res) => {
                    if (res.message) {
                        let batch_qty = res.message;
                        let entries = this.dialog.fields_dict.entries.df.data;
                        let existing_entry = entries.find((entry) => entry.batch_no === batch_no);

                        if (existing_entry) {
                            existing_entry.qty = batch_qty;
                        } else {
                            entries.push({
                                batch_no: batch_no,
                                qty: batch_qty,
                            });
                        }

                        this.dialog.fields_dict.entries.grid.refresh();
                    }
                },
            });
        }
    }
};





//   ==== END Fetch data from items table - A - Select Batch Method ====
// ===============================================================
// ===============================================================










//   ================================================================
//   ================================================================
//   ==== START  This trigger will check if the "Stock Entry Type" is set to
//               "Material Transfer for Manufacture" and then automatically apply the "Add" label to all items  ====





frappe.ui.form.on('Stock Entry', {
    after_save: function (frm) {
        if (frm.doc.docstatus === 0
            && frm.doc.update_create_batch_bundles === 0
            && frm.doc.stock_entry_type === 'Material Transfer for Manufacture'
            && !frm.__creating_bundles) {

            frm.__creating_bundles = true;

            frappe.call({
                method: "omsteel_test_001.omsteel_test_001.production_items_table.create_serial_and_batch_bundles",
                args: { doc_name: frm.doc.name },
                callback: function (response) {
                    if (response.message) {
                        let bundleMap = response.message;

                        frm.doc.items.forEach(function(item) {
                            if (bundleMap[item.item_code]) {
                                item.serial_and_batch_bundle = bundleMap[item.item_code];
                            }
                        });
                        frm.refresh_field('items');

                        frappe.db.set_value('Stock Entry', frm.doc.name, 'update_create_batch_bundles', 1)
                            .then(() => {
                                frm.reload_doc();
//                                frappe.msgprint(__('Serial and Batch Bundles created and updated successfully.'));


                                frappe.show_alert({
                                    message: __('Serial and Batch Bundles created and updated successfully.'),
                                    indicator: 'green'
                                }, 5);



                                frm.__creating_bundles = false;
                            }).catch((err) => {
                                frappe.msgprint(__('Failed to set flag: {0}', [err.message]));
                                frm.__creating_bundles = false;
                            });
                    } else {
                        frm.__creating_bundles = false;
                    }
                },
                error: function (error) {
                    frappe.msgprint(__('Error: {0}', [error.message]));
                    frm.__creating_bundles = false;
                }
            });
        }
    }
});







////===================================================
//
//
//frappe.ui.form.on('Stock Entry', {
//    after_save: function (frm) {
//    if (frm.doc.docstatus === 0 && frm.doc.update_create_batch_bundles === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture') {
//        frappe.call({
//            method: "omsteel_test_001.omsteel_test_001.production_items_table.create_serial_and_batch_bundles",
//            args: {
//                doc_name: frm.doc.name
//            },
//            callback: function (response) {
//                if (response.message) {
////                    frappe.msgprint(__('Serial and Batch Bundles created successfully.'));
//
//
//
//                    let bundleMap = response.message;
//
//                    // Update the Stock Entry Detail table
//                    frm.doc.items.forEach(function(item) {
//                        if (bundleMap[item.item_code]) {
//                            item.serial_and_batch_bundle = bundleMap[item.item_code];
//                        }
//                    });
//
//                    frm.refresh_field('items');
//
//                    frm.set_value('update_create_batch_bundles', 1);
//
//                    frm.save();
//
////                    frappe.msgprint(__('Serial and Batch Bundles created and updated successfully.'));
//
//                }
//            },
//            error: function (error) {
//                frappe.msgprint(__('Error: {0}', [error.message]));
//            }
//        });
//        }
//    }
//});







//   ==== END This trigger will check if the "Stock Entry Type" is set to
//            "Material Transfer for Manufacture" and then automatically apply the "Add" label to all items  ====
// ===============================================================
// ===============================================================
















//   ================================================================
//   ================================================================
//   ==== START  Fetch data from items table - A - Select Batch Method Update (2) ====





//  04AA6D
//  005700
//  4e4e4e
//  563627




frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {

    //    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture' && frm.doc.bom_check === 0) {
//    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture' || frm.doc.stock_entry_type === 'Material Transfer') {
    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture') {
        frm.add_custom_button(__('Select Batch Method (2)'), function() {
            open_item_dialog_aa(frm);
        }).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#563627'
        });
        }
    },


});

function open_item_dialog_aa(frm) {
    let d = new frappe.ui.Dialog({
        title: 'Select Item and Scan Batch Numbers',
        fields: [
            {
                label: 'Item Code',
                fieldname: 'item_code',
                fieldtype: 'Select',
                options: frm.doc.items.map(item => item.item_code),
                reqd: 1
            },
            {
                label: 'Warehouse',
                fieldname: 'warehouse',
                fieldtype: 'Select',
                options: [],
                hidden: 1,
                reqd: 1
            },
            {
                label: 'Scan Batch No',
                fieldname: 'batch_no',
                fieldtype: 'Select',
                options: [],
                hidden: 1,
                reqd: 0
            }
        ],
        primary_action_label: 'Fetch Quantity',
        primary_action(values) {

            fetch_quantity_aa(frm, values.item_code, values.warehouse, values.batch_no);
//            fetch_batch_data(values.item_code, values.warehouse, values.batch_no).then(() => {
//                frappe.msgprint(__('Batch data fetched successfully'));
//            }).catch(err => {
//                frappe.msgprint(__('Error fetching batch data: ') + err.message);
//            });
            d.hide();
        }
    });

    d.fields_dict.item_code.$input.on('change', function() {
        let selected_item_code = d.get_value('item_code');
        let warehouse_field = d.fields_dict.warehouse;
        let batch_no_field = d.fields_dict.batch_no;

        // Fetch warehouses based on the selected item code
        let warehouses = frm.doc.items
            .filter(item => item.item_code === selected_item_code)
            .map(item => item.s_warehouse || item.t_warehouse);

        // Update warehouse field options
        let unique_warehouses = [...new Set(warehouses)];
        warehouse_field.df.options = unique_warehouses.join('\n');

        // Set default value to the first option if available
        if (unique_warehouses.length > 0) {
            d.set_value('warehouse', unique_warehouses[0]);
        }

        warehouse_field.refresh();


        // Fetch batch numbers based on the selected item code and warehouse
        fetch_batch_numbers_aa(selected_item_code).then(batches => {
            // Format batch options to include batch_id and batch_qty
            let batch_options = batches.map(batch => `${batch.batch_id} (Qty: ${batch.batch_qty})`).join('\n');

            // Update batch_no field options
            batch_no_field.df.options = batch_options;
            batch_no_field.refresh();
        }).catch(err => {
            frappe.msgprint(__('Error fetching batch numbers: ') + err.message);
        });
    });

    d.show();
}

function fetch_batch_numbers_aa(item_code) {
    return new Promise((resolve, reject) => {
        frappe.call({
            method: 'omsteel_test_001.omsteel_test_001.production_items_table.fetch_batch_numbers',
            args: {
                item_code: item_code
            },
            callback: function(r) {
                if (r.message) {
                    resolve(r.message);
                } else {
                    resolve([]);
                }
            },
            error: function(err) {
                reject(err);
            }
        });
    });
}

function fetch_batch_data_aa(item_code, warehouse, batch_id) {
    frappe.call({
        method: 'omsteel_test_001.omsteel_test_001.production_items_table.get_batch_data',
        args: {
            item_code: item_code,
            warehouse: warehouse,
            batch_id: batch_id
        },
        callback: function(r) {
            if (r.message) {
                // Format the batch data into a string
                let batch_data_str = r.message.map(batch => {
                    return `Name: ${batch.batch_name}, Batch ID: ${batch.batch_id}, Batch Quantity: ${batch.batch_qty}`;
                }).join('\n');

//                // Display the batch data using frappe.msgprint
//                frappe.msgprint({
//                    title: __('Batch Details'),
//                    indicator: 'green',
//                    message: `<pre>${batch_data_str}</pre>`
//                });
            } else {
                frappe.msgprint(__('No batch data found.'));
            }
        },
        error: function(err) {
            frappe.msgprint(__('Error retrieving batch data: ') + err.message);
        }
    });
}

function fetch_quantity_aa(frm, item_code, warehouse, batch_no) {
    // Find the item in the items table
    let item = frm.doc.items.find(i => i.item_code === item_code);

    if (item) {
        // Fetch batch and serial number details
        select_batch_and_serial_no_aa(frm, item, warehouse, batch_no).then(() => {
//            frappe.msgprint(__('Batch and serial number details fetched successfully'));
        }).catch(err => {
            frappe.msgprint(__('Error fetching batch and serial number details: ') + err.message);
        });
    } else {
        frappe.msgprint(__('Item not found in the table'));
    }
}

function select_batch_and_serial_no_aa(frm, item, warehouse, batch_no) {
    return new Promise((resolve, reject) => {
        frappe.db.get_value("Item", item.item_code, ["has_batch_no", "has_serial_no"]).then((r) => {
            if (r.message && (r.message.has_batch_no || r.message.has_serial_no)) {
                item.has_serial_no = r.message.has_serial_no;
                item.has_batch_no = r.message.has_batch_no;
                item.type_of_transaction = item.s_warehouse ? "Outward" : "Inward";

                new erpnext.BatchPackageSelectorAA(frm, item, (r) => {
                    if (r) {
                        frappe.model.set_value(item.doctype, item.name, {
                            serial_and_batch_bundle: r.name,
                            use_serial_batch_fields: 0,
                            basic_rate: r.avg_rate,
                            qty: Math.abs(r.total_qty) / flt(item.conversion_factor || 1, precision("conversion_factor", item)),
                        });
                        resolve();
                    } else {
                        reject(new Error('Failed to fetch serial and batch package details'));
                    }
                });
            } else {
                reject(new Error('Item does not have batch or serial numbers'));
            }
        }).catch(err => {
            reject(err);
        });
    });
}








// =============  Class  Define the BatchPackageSelector class ================

erpnext.BatchPackageSelectorAA = class BatchPackageSelector {
    constructor(frm, item, callback) {
        this.frm = frm;
        this.item = item;
        this.qty = item.qty;
        this.callback = callback;
        this.bundle = this.item?.is_rejected
            ? this.item.rejected_serial_and_batch_bundle
            : this.item.serial_and_batch_bundle;

        this.make();
        this.render_data();
    }




    make() {
        let label = __("Batch Nos");
        let primary_label = this.bundle ? __("Update") : __("Add");
        primary_label += " " + label;

        this.dialog = new frappe.ui.Dialog({
            title: this.item?.title || primary_label,
            fields: this.get_dialog_fields(),
            primary_action_label: primary_label,
            primary_action: () => this.update_bundle_entries(),
            secondary_action_label: __("Edit Full Form (*)"),
            secondary_action: () => this.edit_full_form(),
            on_form_render: () => {
                // Trigger initial calculation when the dialog is rendered
                this.get_calc_qty_info();

                // Attach event handlers
                this.dialog.get_field("qty").df.onchange = () => this.get_calc_qty_info();
                this.dialog.get_field("scan_batch_no").df.onchange = () => this.get_calc_qty_info();
                this.dialog.get_field("entries").grid.on("data-change", () => this.get_calc_qty_info());


                // Ensure the Enter key doesn't trigger form submission
                this.dialog.get_field("scan_batch_no").$input.off('keydown').on('keydown', function(e) {
                    if (e.which === 13) {
                        e.preventDefault();
                    }
                });


            }


        });

//        // event handler to ignore Enter key for scan_batch_no field
//        this.dialog.get_field("scan_batch_no").$input.on('keypress', function(e) {
//            if (e.which === 13) {
//                e.preventDefault();
//            }
//        });


        this.dialog.get_field("scan_batch_no").$input.off('keydown').on('keydown', function(e) {
                    if (e.which === 13) {
                        e.preventDefault();
                    }
        });


        this.dialog.show();

        // Initialize fields
        let qty = this.item.stock_qty || this.item.transfer_qty || this.item.qty;

        if (this.item?.is_rejected) {
            qty = this.item.rejected_qty;
        }

        qty = Math.abs(qty);
        if (qty > 0) {
            this.dialog.set_value("qty", qty).then(() => {
                if (this.item.batch_no && !this.item.serial_and_batch_bundle) {
                    this.dialog.set_value("scan_batch_no", this.item.batch_no);
                    frappe.model.set_value(this.item.doctype, this.item.name, "batch_no", "");
                }

                this.dialog.fields_dict.entries.grid.refresh();
            });
        }
    }




    get_dialog_fields() {
        let fields = [
            {
                fieldtype: "Data",
                options: "Barcode",
                fieldname: "scan_batch_no",
                label: __("Scan Batch No"),
//                onchange: () => this.scan_barcode_data(),
                onchange: () => {
                    this.scan_barcode_data();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                },
            },

            {
                fieldtype: "Link",
                fieldname: "warehouse",
                label: __("Warehouse"),
                read_only: 1,
                options: "Warehouse",
                default: this.get_warehouse(),
                onchange: () => {
                    this.item.warehouse = this.dialog.get_value("warehouse");
                    this.get_auto_data();
                },
                get_query: () => {
                    return {
                        filters: {
                            is_group: 0,
                            company: this.frm.doc.company,
                        },
                    };
                },
            },
            {
                fieldtype: "Float",
                fieldname: "qty",
                label: __("Qty to Fetch"),
//                onchange: () => this.get_auto_data(),
                onchange: () => {
                    this.get_auto_data();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                },
                read_only: 1
            },


            {
                fieldtype: "Column Break",
            },

            {
                fieldtype: 'Float',
                fieldname: 'calc_qty',
                label: __('Calc Qty'),
//                onchange: () => this.get_auto_data(),
                onchange: () => {
                    this.get_auto_data();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                },
                read_only: 1
            },
            {
                fieldtype: 'Button',
                fieldname: 'remove_all_data_table',
                label: __('Remove All Data Table'),
                click: () => this.clear_all_entries(),
//                click: () => {
//                    this.clear_all_entries();
////                    this.update_difference_qty();
////                    this.update_difference_qty_2();
//                },
//                read_only: 1,
            },
            {
                fieldtype: 'Float',
                fieldname: 'difference_qty',
                label: __('Difference Qty'),
                read_only: 1,
            },
            {
                fieldtype: 'Float',
                fieldname: 'difference_qty_2',
                label: __('Difference Qty 2'),
                read_only: 0,
                hidden: 1,
            },
            {
                fieldtype: 'Float',
                fieldname: 'difference_qty_the_last_child',
                label: __('Difference Qty The Last Child'),
                read_only: 0,
                hidden: 1,
            },
            {
                fieldtype: 'Float',
                fieldname: 'update_qty_the_last_child',
                label: __('Update Qty The Last Child Manual'),
                read_only: 0,
                hidden: 1,
//                onchange: () => this.update_last_child_qty()
                onchange: () => {
                    this.update_last_child_qty();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                },
            },




    //  ---------- Start OLD_a_001-----------------


//            {
//                fieldtype: 'Button',
//                fieldname: 'update_difference_qty_2_button',
//                label: __('Automatically Update the Difference Quantity'),
//                click: () => {
//                    this.update_difference_qty_change();
//                    this.update_difference_qty();
//                    this.update_last_child_qty();
//                    this.update_last_child_qty_2();
//                    this.calculate_qty();
//
//                },
////                click: () => this.update_difference_qty_2(),
////                read_only: 1,
//            },


    //  ---------- End OLD_a_001-----------------




    //    ================  Start new_a_001  ====================================


            // update_difference_qty_2_button :

            {
                fieldtype: 'Button',
                fieldname: 'update_difference_qty_2_button',
                label: __('Auto-Adjust Last Entry'),
                click: () => {
                    this.auto_adjust_last_entry();
                },
            },




    //    ================  End new_a_001  ====================================





    //    ================ Add Start new_a_001  ====================================



        // Add a validation button to the dialog:

        {
            fieldtype: 'Button',
            fieldname: 'validate_quantities',
            label: __('Validate Quantities'),
            click: () => {
                this.calculate_qty();

                const qty_to_fetch = parseFloat(this.dialog.get_value('qty')) || 0;
                const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;
                const tolerance = 0.0001;
                const difference = Math.abs(qty_to_fetch - calc_qty);

                if (difference <= tolerance) {
                    frappe.msgprint({
                        title: __('Validation Success'),
                        message: __('All quantities are properly balanced.'),
                        indicator: 'green'
                    });
                } else {
                    frappe.msgprint({
                        title: __('Validation Failed'),
                        message: __(`Quantity mismatch detected:<br>Required: ${qty_to_fetch}<br>Calculated: ${calc_qty}<br>Difference: ${difference.toFixed(4)}`),
                        indicator: 'red'
                    });
                }
            },
        },



    //    ================ Add End new_a_001  ====================================









            {
                fieldtype: "Section Break",
            },
            {
                fieldname: "entries",
                fieldtype: "Table",
//                allow_bulk_edit: true,
                allow_bulk_edit: false,
                data: [],
//                fields: this.get_dialog_table_fields(),
                fields: this.get_dialog_table_fields().map(field => {
                    field.read_only = true;
                    return field;
                }),
//                onchange: () => {
//                    this.update_difference_qty();
//                    this.update_difference_qty_2();
//                },
                onload: () => {
                    this.setup_table_change_listeners();
                }

            }

        ];

        return fields;
    }




            //  Method to set up change listeners
            setup_table_change_listeners() {
                let table = this.dialog.get_field('entries').grid;

                table.fields.forEach(field => {
                    field.$input.on('change', () => {
                        this.update_difference_qty();
                        this.update_difference_qty_2();
                        this.update_difference_qty_3();
                    });
                });
            }







    //    ================ Add Start new_a_001  ====================================



    // Add a method to auto-adjust the last entry to match required quantity:

    auto_adjust_last_entry() {
        const qty_to_fetch = parseFloat(this.dialog.get_value('qty')) || 0;
        let entries = this.dialog.get_field('entries').grid.get_data();

        if (entries.length === 0) {
            frappe.msgprint(__('No entries to adjust'));
            return;
        }

        let total_without_last = 0;
        for (let i = 0; i < entries.length - 1; i++) {
            total_without_last += parseFloat(entries[i].qty) || 0;
        }

        const required_last_qty = qty_to_fetch - total_without_last;

        if (required_last_qty > 0) {
            entries[entries.length - 1].qty = required_last_qty;
            this.dialog.get_field('entries').grid.refresh();

            this.calculate_qty();

            frappe.show_alert({
                message: __(`Last entry adjusted to ${required_last_qty}`),
                indicator: 'blue'
            });
        } else {
            frappe.show_alert({
                message: __('Cannot adjust: required quantity would be negative or zero'),
                indicator: 'red'
            });
        }
    }





    //    ================  Add End new_a_001  ====================================







    //  ---------- Start OLD_a_001-----------------

//    calculate_qty() {
//        let total_qty = 0;
//        const rows = this.dialog.get_field("entries").grid.get_data();
//        rows.forEach(row => {
//            total_qty += row.qty || 0;
//        });
////        frappe.msgprint("Total Quantity Calculated: " + total_qty);
//        this.dialog.set_value("calc_qty", total_qty);
//
//
//        // Check if calc_qty matches qty
//        const qty_to_fetch = this.dialog.get_value("qty");
//        if (total_qty === qty_to_fetch) {
//            frappe.show_alert({
//                message: __('The calculated quantity matches the required quantity.'),
//                indicator: 'green'
//            });
//        } else {
//            frappe.show_alert({
//                message: __('The calculated quantity does not match the required quantity.'),
//                indicator: 'red'
//            });
//        }
//
//        this.update_difference_qty_2();
//        this.update_difference_qty_3();
//
//    }




    //  ---------- End OLD_a_001-----------------





    //    ================  Start new_a_001  ====================================


    // calculate_qty method:

    calculate_qty() {
        let total_qty = 0;
        const rows = this.dialog.get_field("entries").grid.get_data();

        rows.forEach(row => {
            total_qty += parseFloat(row.qty) || 0;
        });

        this.dialog.set_value("calc_qty", parseFloat(total_qty.toFixed(4)));

        this.update_difference_qty();
        this.update_difference_qty_2();
        this.update_difference_qty_3();

        const qty_to_fetch = parseFloat(this.dialog.get_value("qty")) || 0;
        const tolerance = 0.0001;
        const difference = Math.abs(total_qty - qty_to_fetch);

        if (difference <= tolerance) {
            frappe.show_alert({
                message: __('The calculated quantity matches the required quantity.'),
                indicator: 'green'
            });
        } else {
            frappe.show_alert({
                message: __(`The calculated quantity (${total_qty}) does not match the required quantity (${qty_to_fetch})`),
                indicator: 'red'
            });
        }
    }


    //    ================  End new_a_001  ====================================




    update_last_child_qty() {
        const new_qty = this.dialog.get_value('update_qty_the_last_child');

        if (new_qty !== null && new_qty !== undefined) {
            let entries = this.dialog.get_field('entries').grid.get_data();

            if (entries.length > 0) {
                let last_row = entries[entries.length - 1];
                last_row.qty = new_qty;
                this.dialog.get_field('entries').grid.refresh();
            }

            this.calculate_qty();
            this.update_difference_qty();
            this.update_difference_qty_2();
            this.update_difference_qty_3();
        }
    }




//    update_last_child_qty() {
//        const new_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//
//        let entries = this.dialog.get_field('entries').grid.get_data();
//
//        if (entries.length > 0) {
//            let last_row = entries[entries.length - 1];
//            last_row.qty = new_qty;
//
//            this.dialog.get_field('entries').grid.refresh();
//        }
//    }




    update_last_child_qty_2() {
        let new_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;

        let entries = this.dialog.get_field('entries').grid.get_data();

        if (entries.length > 0) {
            let last_row = entries[entries.length - 1];
            last_row.qty = new_qty;

            this.dialog.get_field('entries').grid.refresh();
        }


        const qty = parseFloat(this.dialog.get_value('qty')) || 0;
        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;
        const difference_qty = calc_qty - qty;

//        this.dialog.set_value('difference_qty', difference_qty);
        this.dialog.set_value('difference_qty', 0);
        this.dialog.get_field('difference_qty').refresh();

    }


//    update_difference_qty_change() {
//        const difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//        let entries = this.dialog.get_field('entries').grid.get_data();
//
//        let total_qty = 0;
//        if (entries.length > 0) {
//            total_qty = entries.reduce((sum, row) => sum + (parseFloat(row.qty) || 0), 0);
//        }
//
//        this.dialog.set_value('difference_qty_2', total_qty);
//
//        if (difference_qty <= 0) {
//            if (entries.length > 0) {
//                entries.pop();
//
//                this.dialog.get_field('entries').grid.set_data(entries);
//                this.dialog.get_field('entries').grid.refresh();
//            }
//        }
//
//    }




    update_difference_qty_change() {
        const difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;

        if (difference_qty <= 0) {
            frappe.msgprint("Negative or Zero Value")
        }

    }


//    clear_all_entries() {
//        let table_field = this.dialog.get_field('entries');
//
//        table_field.df.data = [];
//        table_field.grid.refresh();
//
//        this.calculate_qty();
//        this.update_difference_qty();
//        this.update_difference_qty_2();
//    }




    clear_all_entries() {
        let table_field = this.dialog.get_field('entries');
        table_field.df.data = [];
        table_field.grid.refresh();

        this.calculate_qty();
        this.update_difference_qty();
        this.update_difference_qty_2();
        this.update_difference_qty_3();
    }




//    update_difference_qty() {
//        const qty_to_fetch = parseFloat(this.dialog.get_value('qty')) || 0;
//        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;
//
////        const difference = qty_to_fetch - calc_qty;
//        const difference = ( calc_qty - qty_to_fetch );
//
//        this.dialog.set_value('difference_qty', difference);
//    }





    //  ---------- Start OLD_a_001-----------------


//      update_difference_qty() {
//            const qty_to_fetch = parseFloat(this.dialog.get_value('qty')) || 0;
//            const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;
//            const diff_qty = parseFloat(this.dialog.get_value('difference_qty_the_last_child')) || 0;
//
//    //        const difference = qty_to_fetch - calc_qty;
////            const difference = ( calc_qty - qty_to_fetch );
//
//            const difference_var = ( calc_qty - qty_to_fetch );
//            const difference = ( diff_qty - difference_var );
//
//            this.dialog.set_value('difference_qty', difference);
//        }



    //  ---------- End OLD_a_001-----------------




    //    ================  Start new_a_001  ====================================


    // update_difference_qty method:

    update_difference_qty() {
        const qty_to_fetch = parseFloat(this.dialog.get_value('qty')) || 0;
        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;

        const difference = qty_to_fetch - calc_qty;

        this.dialog.set_value('difference_qty', parseFloat(difference.toFixed(4)));
    }



    //    ================  End new_a_001  ====================================









    update_difference_qty_2() {
//        const calc_difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;

        let entries = this.dialog.get_field('entries').grid.get_data();
        let total_qty = 0;

        if (entries.length > 0) {
            total_qty = entries.reduce((sum, row) => sum + (parseFloat(row.qty) || 0), 0);
        }

        this.dialog.set_value('difference_qty_2', total_qty);

    }








    update_difference_qty_3() {
//        const calc_difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;


        let entries = this.dialog.get_field('entries').grid.get_data();

        let last_qty = 0;

        if (entries.length > 0) {
            last_qty = parseFloat(entries[entries.length - 1].qty) || 0;
        }

        this.dialog.set_value('difference_qty_the_last_child', last_qty);

    }


//    update_difference_qty_2() {
//        const calc_difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//
//        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;
//
//        let entries = this.dialog.get_field('entries').grid.get_data();
//        let last_row_qty = 0;
//
//        if (entries.length > 0) {
//            let last_row = entries[entries.length - 1];
//            last_row_qty = parseFloat(last_row.qty) || 0;
//        }
//
////        const difference_qty_2 = last_row_qty - calc_difference_qty;
//        const difference_qty_2 = calc_qty - calc_difference_qty;
//        this.dialog.set_value('difference_qty_2', difference_qty_2);
//    }





//
//
//    update_difference_qty_2() {
//        const calc_difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//        let entries = this.dialog.get_field('entries').grid.get_data();
//
//        let last_row_qty = 0;
//
//        if (entries.length > 0) {
//            let last_row = entries[entries.length - 1];
//            last_row_qty = parseFloat(last_row.qty) || 0;
//        }
//
//        const difference_qty_2 = last_row_qty - calc_difference_qty;
//        this.dialog.set_value('difference_qty_2', difference_qty_2);
//    }
//
//







    get_dialog_table_fields() {
        return [
            {
                fieldtype: "Link",
                options: "Batch",
                fieldname: "batch_no",
                label: __("Batch No"),
                in_list_view: 1,
                get_query: () => {
                    let is_inward = false;
                    if (
                        (["Purchase Receipt", "Purchase Invoice"].includes(this.frm.doc.doctype) &&
                            !this.frm.doc.is_return) ||
                        (this.frm.doc.doctype === "Stock Entry" &&
                            this.frm.doc.purpose === "Material Receipt")
                    ) {
                        is_inward = true;
                    }

                    return {
                        query: "erpnext.controllers.queries.get_batch_no",
                        filters: {
                            item_code: this.item.item_code,
                            warehouse: this.item.s_warehouse || this.item.t_warehouse || this.item.warehouse,
                            is_inward: is_inward,
                        },
                    };
                },
                onchange: () => {
                    this.fetch_batch_data_aaa();
                    this.calculate_qty();

//                    this.update_difference_qty();
//                    this.update_difference_qty_2();
                },
            },
            {
                fieldtype: "Float",
                fieldname: "qty",
                label: __("Quantity - Total"),
                in_list_view: 1,
                default: 0,
                onchange: () => {
                    this.calculate_qty();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                }

            },
            {
                fieldtype: "Data",
                fieldname: "name",
                label: __("Name"),
                hidden: 0,
            },
        ];
    }



    fetch_batch_data_aaa() {
        const { batch_no, warehouse } = this.dialog.get_values();
        if (batch_no) {
            frappe.call({
                method: 'omsteel_test_001.omsteel_test_001.production_items_table.get_batch_data',
                args: {
                    item_code: this.item.item_code,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                    batch_id: batch_no
                },
                callback: function(r) {
                    if (r.message) {
                        // Format the batch data into a string
                        let batch_data_str = r.message.map(batch => {
                            return `Name: ${batch.batch_name}, Batch ID: ${batch.batch_id}, Batch Quantity: ${batch.batch_qty}`;
                        }).join('\n');

                        // Display the batch data using frappe.msgprint
                        frappe.msgprint({
                            title: __('Batch Details'),
                            indicator: 'green',
                            message: `<pre>${batch_data_str}</pre>`
                        });
                    } else {
                        frappe.msgprint(__('No batch data found.'));
                    }
                },
                error: function(err) {
                    frappe.msgprint(__('Error retrieving batch data: ') + err.message);
                }
            });
        }
    }

    get_auto_data() {
        let { qty, based_on } = this.dialog.get_values();

        if (this.item.serial_and_batch_bundle || this.item.rejected_serial_and_batch_bundle) {
            if (this.qty && qty === Math.abs(this.qty)) {
                return;
            }
        }

        if (this.item.batch_no) {
            return;
        }

        if (!based_on) {
            based_on = "FIFO";
        }

        if (qty) {
            frappe.call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_auto_data",
                args: {
                    item_code: this.item.item_code,
                    warehouse: this.item.warehouse || this.item.s_warehouse,
                    has_batch_no: this.item.has_batch_no,
                    qty: qty,
                    based_on: based_on,
                },
                callback: (r) => {
                    if (r.message) {
                        this.dialog.fields_dict.entries.df.data = r.message;
                        this.dialog.fields_dict.entries.grid.refresh();
                    }
                },
            });
        }
    }





    scan_barcode_data() {
    const { scan_batch_no } = this.dialog.get_values();

        if (scan_batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.is_serial_batch_no_exists",
                args: {
                    item_code: this.item.item_code,
                    type_of_transaction: this.item.type_of_transaction,
                    batch_no: scan_batch_no,
                },
                callback: (r) => {
////                    this.update_batch_no();
                    this.update_batch_no_bb();
////                    this.fetch_batch_qty(scan_batch_no, warehouse);
                },
            });
        }

        this.calculate_qty();
    }

    fetch_batch_qty(batch_no, warehouse) {
        frappe.call({
            method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
            args: {
                batch_no: batch_no,
                warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
            },
            callback: (res) => {
                if (res.message) {
                    let batch_qty = res.message;
                    let entries = this.dialog.fields_dict.entries.df.data;
                    let existing_entry = entries.find((entry) => entry.batch_no === batch_no);

                    if (existing_entry) {
                        existing_entry.qty = batch_qty;
                    } else {
                        entries.push({
                            batch_no: batch_no,
                            qty: batch_qty,
                        });
                    }

                    this.dialog.fields_dict.entries.grid.refresh();
                    this.dialog.fields_dict.scan_batch_no.set_value("");
                } else {
                    frappe.msgprint(__('No quantity found for the batch.'));
                }
            },
        });
    }






    update_batch_no_bb() {
        const { scan_batch_no, warehouse } = this.dialog.get_values();

        if (scan_batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
                args: {
                    batch_no: scan_batch_no,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                },
                callback: (res) => {
                    if (res.message) {
                        let batch_qty = res.message;
                        let entries = this.dialog.fields_dict.entries.df.data;
                        let existing_entry = entries.find((entry) => entry.batch_no === scan_batch_no);

                        if (existing_entry) {
//                            frappe.msgprint(__('Batch No already exists in the table.'));

                            frappe.show_alert({
                                message: __('Batch No already exists in the table.'),
                                indicator: 'red'
                            });

                            this.dialog.fields_dict.scan_batch_no.set_value("");
                        } else {
                            entries.push({
                                batch_no: scan_batch_no,
                                qty: batch_qty,
                            });

                            this.dialog.fields_dict.entries.grid.refresh();
                            this.dialog.fields_dict.scan_batch_no.set_value("");
                        }
                    } else {
//                        frappe.msgprint(__('No quantity found for the batch.'));
                        frappe.show_alert({
                                message: __('No quantity found for the batch.'),
                                indicator: 'red'
                        });
                    }
                },
            });
        }
    }




    update_batch_no() {
        const { scan_batch_no } = this.dialog.get_values();

        if (scan_batch_no) {
            let existing_row = this.dialog.fields_dict.entries.df.data.filter((d) => {
                if (d.batch_no === scan_batch_no) {
                    return d;
                }
            });

            if (existing_row?.length) {
                existing_row[0].qty += 1;
            } else {
                this.dialog.fields_dict.entries.df.data.push({
                    batch_no: scan_batch_no,
                    qty: 1,
                });
            }

            this.dialog.fields_dict.scan_batch_no.set_value("");
        }

        this.dialog.fields_dict.entries.grid.refresh();
    }



    //  ---------- Start OLD_a_001-----------------

//    update_bundle_entries() {
//        let entries = this.dialog.get_values().entries;
//        let warehouse = this.dialog.get_value("warehouse");
//
//        if ((entries && !entries.length) || !entries) {
//            frappe.throw(__("Please add at least one Batch No"));
//        }
//
//        if (!warehouse) {
//            frappe.throw(__("Please select a Warehouse"));
//        }
//
//        // Calculate total quantity
//        let total_qty = 0;
//        entries.forEach(row => {
//            total_qty += row.qty || 0;
//        });
//
//        // Get the value of qty to fetch
//        const qty_to_fetch = this.dialog.get_value("qty");
//
//        // Check if calc_qty matches qty_to_fetch
//        if (total_qty !== qty_to_fetch) {
//            frappe.show_alert({
//                message: __('The calculated quantity does not match the required quantity.'),
//                indicator: 'red'
//            });
//            return;
//        } else {
//            frappe.show_alert({
//                message: __('The calculated quantity matches the required quantity.'),
//                indicator: 'green'
//            });
//        }
//
//        frappe
//            .call({
//                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.add_serial_batch_ledgers",
//                args: {
//                    entries: entries,
//                    child_row: this.item,
//                    doc: this.frm.doc,
//                    warehouse: warehouse,
//                },
//            })
//            .then((r) => {
//                this.callback && this.callback(r.message);
//                this.frm.save();
//                this.dialog.hide();
//            });
//    }


    //  ---------- End OLD_a_001-----------------


    //    ================  Start new_a_001  ====================================



    // update_bundle_entries() method:

    update_bundle_entries() {
        let entries = this.dialog.get_values().entries;
        let warehouse = this.dialog.get_value("warehouse");

        if ((entries && !entries.length) || !entries) {
            frappe.throw(__("Please add at least one Batch No"));
        }

        if (!warehouse) {
            frappe.throw(__("Please select a Warehouse"));
        }

        let total_qty = 0;
        entries.forEach(row => {
            total_qty += parseFloat(row.qty) || 0;
        });

        const qty_to_fetch = parseFloat(this.dialog.get_value("qty")) || 0;

        const tolerance = 0.0001;
        const qty_difference = Math.abs(total_qty - qty_to_fetch);

        if (qty_difference > tolerance) {
            frappe.show_alert({
                message: __(`The calculated quantity (${total_qty}) does not match the required quantity (${qty_to_fetch}). Difference: ${qty_difference.toFixed(4)}`),
                indicator: 'red'
            });
            return;
        } else {
            frappe.show_alert({
                message: __('The calculated quantity matches the required quantity.'),
                indicator: 'green'
            });
        }

        frappe
            .call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.add_serial_batch_ledgers",
                args: {
                    entries: entries,
                    child_row: this.item,
                    doc: this.frm.doc,
                    warehouse: warehouse,
                },
            })
            .then((r) => {
                this.callback && this.callback(r.message);
                this.frm.save();
                this.dialog.hide();
            });
    }




    //    ================  End new_a_001  ====================================




    edit_full_form() {
        let bundle_id = this.item.serial_and_batch_bundle;
        if (!bundle_id) {
            let _new = frappe.model.get_new_doc("Serial and Batch Bundle", null, null, true);

            _new.item_code = this.item.item_code;
            _new.warehouse = this.get_warehouse();
            _new.has_batch_no = this.item.has_batch_no;
            _new.type_of_transaction = this.item.type_of_transaction;
            _new.company = this.frm.doc.company;
            _new.voucher_type = this.frm.doc.doctype;
            bundle_id = _new.name;
        }

        frappe.set_route("Form", "Serial and Batch Bundle", bundle_id);
        this.dialog.hide();
    }

    get_warehouse() {
        return this.item?.type_of_transaction === "Outward"
            ? this.item.warehouse || this.item.s_warehouse
            : this.item.warehouse || this.item.t_warehouse;
    }

    render_data() {
        if (this.bundle || this.frm.doc.is_return) {
            frappe
                .call({
                    method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_serial_batch_ledgers",
                    args: {
                        item_code: this.item.item_code,
                        name: this.bundle,
                        voucher_no: !this.frm.is_new() ? this.item.parent : "",
                        child_row: this.frm.doc.is_return ? this.item : "",
                    },
                })
                .then((r) => {
                    if (r.message) {
                        this.set_data(r.message);
                    }
                });
        }
    }

    set_data(data) {
        data.forEach((d) => {
            d.qty = Math.abs(d.qty);
            d.name = d.child_row || d.name;
            this.dialog.fields_dict.entries.df.data.push(d);
        });

        this.dialog.fields_dict.entries.grid.refresh();
    }

    fetch_batch_qty() {
        const { batch_no, warehouse } = this.dialog.get_values();
        if (batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
                args: {
                    batch_no: batch_no,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                },
                callback: (res) => {
                    if (res.message) {
                        let batch_qty = res.message;
                        let entries = this.dialog.fields_dict.entries.df.data;
                        let existing_entry = entries.find((entry) => entry.batch_no === batch_no);

                        if (existing_entry) {
                            existing_entry.qty = batch_qty;
                        } else {
                            entries.push({
                                batch_no: batch_no,
                                qty: batch_qty,
                            });
                        }

                        this.dialog.fields_dict.entries.grid.refresh();
                    }
                },
            });
        }
    }
};






//   ==== END Fetch data from items table - A - Select Batch Method Update (2) ====
// ===============================================================
// ===============================================================











//   ================================================================
//   ================================================================
//   ==== START Fetch data from items table - Function to select batch and serial number ====








frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {
        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture' || frm.doc.stock_entry_type === 'Material Transfer') {
            frm.add_custom_button(__('Fetch Batch and Quantity'), function() {
                open_item_dialog(frm);
            }, __("Fetch Additional Batch"))
            .addClass('btn-warning')
            .css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472',
                'margin-top': '15px',
                'margin-bottom': '8px'
            });
        }
    }
});




function open_item_dialog(frm) {
    let d = new frappe.ui.Dialog({
        title: 'Select Item and Scan Batch Numbers',
        fields: [
            {
                label: 'Item Code',
                fieldname: 'item_code',
                fieldtype: 'Select',
                options: frm.doc.items.map(item => item.item_code),
                reqd: 1
            },
            {
                label: 'Warehouse',
                fieldname: 'warehouse',
                fieldtype: 'Select',
                options: [],
                reqd: 1
            },
            {
                label: 'Scan Batch No',
                fieldname: 'batch_no',
                fieldtype: 'Select',
                options: [],
                reqd: 0
            }
        ],
        primary_action_label: 'Fetch Quantity',
        primary_action(values) {
            fetch_quantity(frm, values.item_code, values.warehouse, values.batch_no);
//            fetch_batch_data(values.item_code, values.warehouse, values.batch_no).then(() => {
//                frappe.msgprint(__('Batch data fetched successfully'));
//            }).catch(err => {
//                frappe.msgprint(__('Error fetching batch data: ') + err.message);
//            });
            d.hide();
        }
    });

    d.fields_dict.item_code.$input.on('change', function() {
        let selected_item_code = d.get_value('item_code');
        let warehouse_field = d.fields_dict.warehouse;
        let batch_no_field = d.fields_dict.batch_no;

        // Fetch warehouses based on the selected item code
        let warehouses = frm.doc.items
            .filter(item => item.item_code === selected_item_code)
            .map(item => item.s_warehouse || item.t_warehouse);

        // Update warehouse field options
        let unique_warehouses = [...new Set(warehouses)];
        warehouse_field.df.options = unique_warehouses.join('\n');

        // Set default value to the first option if available
        if (unique_warehouses.length > 0) {
            d.set_value('warehouse', unique_warehouses[0]);
        }

        warehouse_field.refresh();


        // Fetch batch numbers based on the selected item code and warehouse
        fetch_batch_numbers(selected_item_code).then(batches => {
            // Format batch options to include batch_id and batch_qty
            let batch_options = batches.map(batch => `${batch.batch_id} (Qty: ${batch.batch_qty})`).join('\n');

            // Update batch_no field options
            batch_no_field.df.options = batch_options;
            batch_no_field.refresh();
        }).catch(err => {
            frappe.msgprint(__('Error fetching batch numbers: ') + err.message);
        });
    });



//        // Fetch batch numbers based on the selected item code and warehouse
//        fetch_batch_numbers(selected_item_code).then(batches => {
//            // Format batch options to include batch_id and batch_qty
////            let batch_options = batches.map(batch => `${batch.batch_id} (Qty: ${batch.batch_qty})`).join('\n');
//            let batch_options = batches.map(batch => `${batch.batch_id}`).join('\n');
//
//            // Update batch_no field options
//            batch_no_field.df.options = batch_options;
//            batch_no_field.refresh();
//        }).catch(err => {
//            frappe.msgprint(__('Error fetching batch numbers: ') + err.message);
//        });
//    });


    d.show();
}

function fetch_batch_numbers(item_code) {
    return new Promise((resolve, reject) => {
        frappe.call({
            method: 'omsteel_test_001.omsteel_test_001.production_items_table.fetch_batch_numbers',
            args: {
                item_code: item_code
            },
            callback: function(r) {
                if (r.message) {
                    resolve(r.message);
                } else {
                    resolve([]);
                }
            },
            error: function(err) {
                reject(err);
            }
        });
    });
}

function fetch_batch_data(item_code, warehouse, batch_id) {
    frappe.call({
        method: 'omsteel_test_001.omsteel_test_001.production_items_table.get_batch_data',
        args: {
            item_code: item_code,
            warehouse: warehouse,
            batch_id: batch_id
        },
        callback: function(r) {
            if (r.message) {
                // Format the batch data into a string
                let batch_data_str = r.message.map(batch => {
                    return `Name: ${batch.batch_name}, Batch ID: ${batch.batch_id}, Batch Quantity: ${batch.batch_qty}`;
                }).join('\n');

//                // Display the batch data using frappe.msgprint
//                frappe.msgprint({
//                    title: __('Batch Details'),
//                    indicator: 'green',
//                    message: `<pre>${batch_data_str}</pre>`
//                });
            } else {
                frappe.msgprint(__('No batch data found.'));
            }
        },
        error: function(err) {
            frappe.msgprint(__('Error retrieving batch data: ') + err.message);
        }
    });
}

function fetch_quantity(frm, item_code, warehouse, batch_no) {
    // Find the item in the items table
    let item = frm.doc.items.find(i => i.item_code === item_code);

    if (item) {
        // Fetch batch and serial number details
        select_batch_and_serial_no(frm, item, warehouse, batch_no).then(() => {
//            frappe.msgprint(__('Batch and serial number details fetched successfully'));
        }).catch(err => {
            frappe.msgprint(__('Error fetching batch and serial number details: ') + err.message);
        });
    } else {
        frappe.msgprint(__('Item not found in the table'));
    }
}

function select_batch_and_serial_no(frm, item, warehouse, batch_no) {
    return new Promise((resolve, reject) => {
        frappe.db.get_value("Item", item.item_code, ["has_batch_no", "has_serial_no"]).then((r) => {
            if (r.message && (r.message.has_batch_no || r.message.has_serial_no)) {
                item.has_serial_no = r.message.has_serial_no;
                item.has_batch_no = r.message.has_batch_no;
                item.type_of_transaction = item.s_warehouse ? "Outward" : "Inward";

                new erpnext.SerialBatchPackageSelector(frm, item, (r) => {
                    if (r) {
                        frappe.model.set_value(item.doctype, item.name, {
                            serial_and_batch_bundle: r.name,
                            use_serial_batch_fields: 0,
                            basic_rate: r.avg_rate,
                            qty: Math.abs(r.total_qty) / flt(item.conversion_factor || 1, precision("conversion_factor", item)),
                        });
                        resolve();
                    } else {
                        reject(new Error('Failed to fetch serial and batch package details'));
                    }
                });
            } else {
                reject(new Error('Item does not have batch or serial numbers'));
            }
        }).catch(err => {
            reject(err);
        });
    });
}





//   ==== END Fetch data from items table - Function to select batch and serial number ====
//   ================================================================
//   ================================================================








//   ================================================================
//   ================================================================
//   ==== START Making custom stock entry with qty ====











//frappe.ui.form.on('Work Order', {
//    refresh: function(frm) {
//        if (frm.doc.status != "Closed" && frm.doc.docstatus === 1) {
//            frm.add_custom_button(__('Modify Qty'), function() {
//                frm.trigger('show_custom_dialog');
//            });
//        }
//    },
//
//    show_custom_dialog: function(frm) {
//        let max = this.get_max_transferable_qty(frm, __("Modify"));
//        let dialog = new frappe.ui.Dialog({
//            title: __("Modify Quantity"),
//            fields: [
//                {
//                    fieldtype: "Float",
//                    label: __("Qty"),
//                    fieldname: "qty",
//                    description: __("Max: {0}", [max]),
//                    default: max,
//                }
//            ],
//            primary_action_label: __('Submit'),
//            primary_action: (data) => {
//                let entered_qty = data.qty;
//
//                max += (frm.doc.qty * (frm.doc.__onload.overproduction_percentage || 0.0)) / 100;
//                if (entered_qty > max) {
//                    frappe.msgprint(__("Quantity must not be more than {0}", [max]));
//                    return;
//                }
//
//                frappe.msgprint(__('Quantity updated successfully.'));
//                dialog.hide();
//            }
//        });
//
//        dialog.$wrapper.find('.modal-footer').append(`
//            <button class="btn btn-primary" id="modify-qty-btn">
//                ${__('Modify Qty')}
//            </button>
//        `);
//
//        dialog.$wrapper.find('#modify-qty-btn').on('click', function() {
//            let entered_qty = dialog.get_values().qty;
//
//            max += (frm.doc.qty * (frm.doc.__onload.overproduction_percentage || 0.0)) / 100;
//            if (entered_qty > max) {
//                frappe.msgprint(__("Quantity must not be more than {0}", [max]));
//                return;
//            }
//
//            frappe.msgprint(__('Quantity modified successfully.'));
//            dialog.hide();
//        });
//
//        dialog.show();
//    }
//});















// Calculate calculate_difference_qty_a_010

frappe.ui.form.on('Work Order', {
//    refresh: function(frm) {
    onload: function(frm) {
        if (frm.doc.docstatus === 0 || frm.doc.docstatus === 1) {
            update_difference(frm);
        }
    },
    produced_qty: function(frm) {
        if (frm.doc.docstatus === 0 || frm.doc.docstatus === 1) {
            update_difference(frm);
        }
    },
    process_loss_qty: function(frm) {
        if (frm.doc.docstatus === 0 || frm.doc.docstatus === 1) {
            update_difference(frm);
        }
    }
});



function update_difference(frm) {
    if (frm.doc.qty !== undefined && frm.doc.produced_qty !== undefined && frm.doc.process_loss_qty !== undefined
    && frm.doc.material_transferred_for_manufacturing !== undefined) {
        let total_produced_loss = flt(frm.doc.produced_qty) + flt(frm.doc.process_loss_qty);
        let difference = flt(frm.doc.material_transferred_for_manufacturing) - total_produced_loss;
        difference = difference < 0 ? 0 : difference;

        frm.set_value('calculate_difference_qty_a_010', difference);
    }
}




//function update_difference(frm) {
//    if (frm.doc.qty !== undefined && frm.doc.produced_qty !== undefined && frm.doc.process_loss_qty !== undefined) {
//        let total_produced_loss = flt(frm.doc.produced_qty) + flt(frm.doc.process_loss_qty);
//        let difference = flt(frm.doc.qty) - total_produced_loss;
//        difference = difference < 0 ? 0 : difference;
//
//        frm.set_value('calculate_difference_qty_a_010', difference);
//    }
//}








//   ==== END Making custom stock entry with qty ====
//   ================================================================
//   ================================================================








//   ================================================================
//   ================================================================
//   ==== START Batch Number Series cannot contain spaces ====


frappe.ui.form.on('Item', {
    validate: function(frm) {
        let batch_number_series = frm.doc.batch_number_series;

        if (batch_number_series && batch_number_series.includes(' ')) {
            frappe.show_alert({
                            message: __("Batch Number Series cannot contain spaces"),
                            indicator: 'red'
            });

            frappe.validated = false;
        }
    }
});


//   ==== END Batch Number Series cannot contain spaces ====
//   ================================================================
//   ================================================================









//   ================================================================
//   ================================================================
//   ==== START Stock Entry Refresh After Submit====



frappe.ui.form.on('Stock Entry', {
    on_submit: function(frm) {
        if (frm.doc.stock_entry_type === 'Manufacture') {
            frm.reload_doc();
        }
    }
});




//   ==== END Stock Entry Refresh After Submit ====
//   ================================================================
//   ================================================================







//   ================================================================
//   ================================================================
//   ==== START Set the scrap_material_cost and base_scrap_material_cost to 0 ====


////frm.set_value('scrap_material_cost', 0);
//
//
//frappe.ui.form.on('BOM', {
//    validate: function(frm) {
//
//        if (frm.doc.docstatus === 0) {
//
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.update_bom_cost",
//                args: {
//                    doc: frm.doc.name
//                },
//                callback: function(r) {
//                    if (!r.exc) {
//                frappe.show_alert({
//                        message: __('Update BOM Cost successfully'),
//                        indicator: 'green'
//                    });
//                frm.reload_doc();
//                }
//                }
//            });
//
//        }
//
//    }
//});





//   ==== END Set the scrap_material_cost and base_scrap_material_cost to 0  ====
//   ================================================================
//   ================================================================



////  ============= ** { Change Raw Material Cost } ** ===============
//
////   ================================================================
////   ================================================================
////   =======  Update the Cost (Valuation Rate)  ========
//
//
//
//frappe.ui.form.on('Stock Entry', {
////    validate: function (frm) {
//    after_save: function (frm) {
//        if (frm.doc.stock_entry_type === 'Material Transfer for Manufacture') {
////        if (frm.doc.stock_entry_type === 'Material Transfer for Manufacture' || frm.doc.stock_entry_type === 'Manufacture') {
//            let promises = [];
//
//            frm.doc.items.forEach(item => {
//                let promise = frappe.call({
//                    method: "omsteel_test_001.omsteel_test_001.production_items_table.update_stock_entry_valuation_rate",
//                    args: {
//                        docname: frm.doc.name,
//                        item_code: item.item_code,
//                    }
//                });
//                promises.push(promise);
//            });
//
//            Promise.all(promises).then(results => {
//                frappe.show_alert({
//                    message: __('Updated Cost for all items'),
//                    indicator: 'green'
//                });
//                frm.reload_doc();
//            }).catch(error => {
//                frappe.show_alert({
//                    message: __('An error occurred: {0}').format(error.message),
//                    indicator: 'red'
//                });
//            });
//        }
//    }
//});
//
//
//
////  ============= ** { Change Raw Material Cost } ** ===============
//
//
////   ================================================================
////   ================================================================











//   ================================================================
//   ================================================================
//   ==== START Calc Valuation Rate IN Material Transfer for Manufacture ====




frappe.ui.form.on("Stock Entry", {
    refresh: function(frm) {
        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture') {
            let promises = [];

            frm.doc.items.forEach(item => {
                let button = frm.add_custom_button(__('Update Valuation Rate'), function() {
                    let promise = frappe.call({
                        method: "omsteel_test_001.omsteel_test_001.production_items_table.update_valuation_rate_in_material_transfer_for_manufacture",
                        args: {
                            "doc": frm.doc.name,
                            "item_code": item.item_code,
                        },
                        callback: function(response) {
                            if (response && !response.exc) {
                                frm.refresh_field('items');
                                frm.reload_doc();
                            }
                        }
                    });
                    promises.push(promise);
                });

                button.addClass('btn-warning').css({
                    'color': 'white',
                    'font-weight': 'bold',
                    'background-color': '#274472'
                });
            });

            if (promises.length > 0) {
                Promise.all(promises).then(results => {
                    frappe.show_alert({
                        message: __('Update Valuation Rate for all Items'),
                        indicator: 'green'
                    });
                    frm.reload_doc();
                }).catch(error => {
                    frappe.show_alert({
                        message: __('An error occurred: {0}').format(error.message),
                        indicator: 'red'
                    });
                });
            }
        }
    },
});






//frappe.ui.form.on("Stock Entry", {
//    refresh: function(frm) {
//        if (frm.doc.docstatus === 1 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture') {
//            let promises = [];
//
//            frm.doc.items.forEach(item => {
//                let button = frm.add_custom_button(__('After Submit Valuation Rate'), function() {
//                    let promise = frappe.call({
//                        method: "omsteel_test_001.omsteel_test_001.production_items_table.update_valuation_rate_in_material_transfer_for_manufacture",
//                        args: {
//                            "doc": frm.doc.name,
//                            "item_code": item.item_code,
//                        },
//                        callback: function(response) {
//                            if (response && !response.exc) {
//                                frm.refresh_field('items');
//                                frm.reload_doc();
//                            }
//                        }
//                    });
//                    promises.push(promise);
//                });
//
//                button.addClass('btn-warning').css({
//                    'color': 'white',
//                    'font-weight': 'bold',
//                    'background-color': '#274472'
//                });
//            });
//
//            if (promises.length > 0) {
//                Promise.all(promises).then(results => {
//                    frappe.show_alert({
//                        message: __('Update Valuation Rate for all Items'),
//                        indicator: 'green'
//                    });
//                    frm.reload_doc();
//                }).catch(error => {
//                    frappe.show_alert({
//                        message: __('An error occurred: {0}').format(error.message),
//                        indicator: 'red'
//                    });
//                });
//            }
//        }
//    },
//});




frappe.ui.form.on("Stock Entry", {
    on_submit: function(frm) {
        if (frm.doc.stock_entry_type === 'Material Transfer for Manufacture') {
            let promises = [];

            frm.doc.items.forEach(item => {
                let promise = frappe.call({
                    method: "omsteel_test_001.omsteel_test_001.production_items_table.update_valuation_rate_in_material_transfer_for_manufacture",
                    args: {
                        "doc": frm.doc.name,
                        "item_code": item.item_code,
                    },
                    callback: function(response) {
                        if (response && !response.exc) {
                            frm.refresh_field('items');
                            frm.reload_doc();
                        }
                    }
                });
                promises.push(promise);
            });

            if (promises.length > 0) {
                Promise.all(promises).then(results => {
                    frappe.show_alert({
                        message: __('Update Valuation Rate for all Items'),
                        indicator: 'green'
                    });
                    frm.reload_doc();
                }).catch(error => {
                    frappe.show_alert({
                        message: __('An error occurred: {0}').format(error.message),
                        indicator: 'red'
                    });
                });
            }
        }
    },
});




//   ==== END Calc Valuation Rate IN Material Transfer for Manufacture ====
//   ================================================================
//   ================================================================












//   ================================================================
//   ================================================================
//   ==== START Custom override for get_items_for_mr (Production Plan) ====



//frappe.ui.form.on('Production Plan', {
//    get_items_for_mr: function(frm) {
//        if (!frm.doc.for_warehouse) {
//            frm.trigger("toggle_for_warehouse");
//            frappe.throw(__("Select the Warehouse"));
//        }
//
//        frappe.msgprint("Custom override for get_items_for_mr is triggered");
//
//        frm.events.get_items_for_material_requests(frm, [
//            {
//                warehouse: frm.doc.for_warehouse,
//            },
//        ]);
//    }
//});








//frappe.ui.form.on('Production Plan', {
//    get_items_for_mr: function(frm) {
//        if (!frm.doc.for_warehouse) {
//            frm.trigger("toggle_for_warehouse");
//            frappe.throw(__("Select the Warehouse"));
//        }
//
////        frappe.msgprint("Custom override for get_items_for_mr is triggered");
//
//
//
//        frappe.call({
//            method: "omsteel_test_001.overrides.production_plan.CustomProductionPlan.get_items_for_material_requests",
//            args: {
//                warehouses: [{ warehouse: frm.doc.for_warehouse }]
//            },
//            callback: function(response) {
//                if (response.message) {
//                    frappe.msgprint(__("Response from Python: " + response.message));
//                }
//            }
//        });
//
//
//    }
//});












frappe.ui.form.on('Production Plan', {
    get_items_for_mr_a_010: function(frm) {
        frappe.call({
            method: "omsteel_test_001.omsteel_test_001.production_items_table.get_items_for_material_requests_a",
            args: {
                "doc": frm.doc.name,
                "warehouses": frm.doc.for_warehouse ? [frm.doc.for_warehouse] : []
            },
//            freeze: true,
            callback: function(response) {
                if (response.message) {

                    frm.refresh_field('mr_items');
                    frm.reload_doc();
//                    frappe.msgprint(__('Response from Python: ' + response.message));
                }
            }
        });
    }
});

















//   ==== END Custom override for get_items_for_mr (Production Plan) ====
//   ================================================================
//   ================================================================












////   ================================================================
////   ================================================================
////   ==== START Loop through all items in the Stock Entry Detail child table and make 'qty' editable ====
//
//
//
//
//frappe.ui.form.on('Stock Entry', {
//    onload: function(frm) {
//        if (frm.doc.stock_entry_type === 'Material Transfer') {
//            frm.fields_dict['items'].grid.get_field('qty').df.read_only = 0;
//            frm.fields_dict['items'].grid.refresh();
//        }
//    },
//
//    refresh: function(frm) {
//        if (frm.doc.stock_entry_type === 'Material Transfer') {
//            frm.fields_dict['items'].grid.get_field('qty').df.read_only = 0;
//            frm.fields_dict['items'].grid.refresh();
//        }
//    },
//
//});
//
//
//
//
//
//
//
////   ==== END Loop through all items in the Stock Entry Detail child table and make 'qty' editable ====
////   ================================================================
////   ================================================================







//   ================================================================
//   ================================================================
//   ==== START Check if the value is "Material Transfer" and toggles the qty field in the items table to be editable ====



frappe.ui.form.on('Stock Entry', {
    onload: function (frm) {
        toggle_qty_editable(frm);
    },
    refresh: function (frm) {
        toggle_qty_editable(frm);
    },
    stock_entry_type: function (frm) {
        toggle_qty_editable(frm);
    }
});

//function toggle_qty_editable(frm) {
//    if (frm.fields_dict.items && frm.fields_dict.items.grid) {
//        const editable = frm.doc.stock_entry_type === "Material Transfer";
//
//        frm.fields_dict.items.grid.grid_rows.forEach(function (row) {
//            row.toggle_editable('qty', editable);
//        });
//    }
//}




//function toggle_qty_editable(frm) {
//    if (frm.fields_dict.items && frm.fields_dict.items.grid) {
//        const editable = frm.doc.stock_entry_type === "Material Transfer";
//
//        frm.fields_dict.items.grid.update_docfield_property('qty', 'read_only', !editable);
//
//        frm.fields_dict.items.grid.refresh();
//    }
//}




function toggle_qty_editable(frm) {
    if (frm.fields_dict.items && frm.fields_dict.items.grid) {
        const editable = ["Material Transfer", "Material Issue", "Repack"].includes(frm.doc.stock_entry_type);

        frm.fields_dict.items.grid.update_docfield_property('qty', 'read_only', !editable);
        frm.fields_dict.items.grid.refresh();
    }
}






////  ----------------------------------------
//
//frappe.ui.form.on('Stock Entry', {
//    stock_entry_type: function(frm) {
//
//        if (frm.doc.stock_entry_type === "Material Transfer") {
//
//            frm.fields_dict.items.grid.wrapper.find('.grid-row').each(function(index, row) {
//                frm.fields_dict.items.grid.grid_rows[index].toggle_editable('qty', true);
//            });
//        } else {
//
//            frm.fields_dict.items.grid.wrapper.find('.grid-row').each(function(index, row) {
//                frm.fields_dict.items.grid.grid_rows[index].toggle_editable('qty', false);
//            });
//        }
//    }
//});



//   ==== END Check if the value is "Material Transfer" and toggles the qty field in the items table to be editable ====
//   ================================================================
//   ================================================================










//   ================================================================
//   ================================================================
//   ==== START Hide elements Progress Bar ====



frappe.ui.form.on('Work Order', {
    onload(frm) {
        const elements = document.querySelectorAll('.row.form-dashboard-section.progress-area');
        elements.forEach(function(element) {
            element.style.display = 'none';
        });
    }
});




//   ==== END Hide elements Progress Bar ====
//   ================================================================
//   ================================================================











//   ================================================================
//   ================================================================
//   ==== START  Fetch data from items table - A - Select Batch Method Update (3) Material Transfer ====





//  04AA6D
//  005700
//  4e4e4e
//  563627
//  563627



frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {

//    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer for Manufacture' || frm.doc.stock_entry_type === 'Material Transfer') {
    if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Material Transfer') {
        frm.add_custom_button(__('Select Batch Method (3)'), function() {
            open_item_dialog_aa_test(frm);
        }).addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472',
//                'margin-top': '15px',
//                'margin-bottom': '8px'
        });
        }
    },


});

function open_item_dialog_aa_test(frm) {
    let d = new frappe.ui.Dialog({
        title: 'Select Item and Scan Batch Numbers',
        fields: [
            {
                label: 'Item Code',
                fieldname: 'item_code',
                fieldtype: 'Select',
                options: frm.doc.items.map(item => item.item_code),
                reqd: 1
            },
            {
                label: 'Warehouse',
                fieldname: 'warehouse',
                fieldtype: 'Select',
                options: [],
                hidden: 1,
                reqd: 1
            },
            {
                label: 'Scan Batch No',
                fieldname: 'batch_no',
                fieldtype: 'Select',
                options: [],
                hidden: 1,
                reqd: 0
            }
        ],
        primary_action_label: 'Fetch Quantity',
        primary_action(values) {

            fetch_quantity_aa_test(frm, values.item_code, values.warehouse, values.batch_no);
//            fetch_batch_data(values.item_code, values.warehouse, values.batch_no).then(() => {
//                frappe.msgprint(__('Batch data fetched successfully'));
//            }).catch(err => {
//                frappe.msgprint(__('Error fetching batch data: ') + err.message);
//            });
            d.hide();
        }
    });

    d.fields_dict.item_code.$input.on('change', function() {
        let selected_item_code = d.get_value('item_code');
        let warehouse_field = d.fields_dict.warehouse;
        let batch_no_field = d.fields_dict.batch_no;

        // Fetch warehouses based on the selected item code
        let warehouses = frm.doc.items
            .filter(item => item.item_code === selected_item_code)
            .map(item => item.s_warehouse || item.t_warehouse);

        // Update warehouse field options
        let unique_warehouses = [...new Set(warehouses)];
        warehouse_field.df.options = unique_warehouses.join('\n');

        // Set default value to the first option if available
        if (unique_warehouses.length > 0) {
            d.set_value('warehouse', unique_warehouses[0]);
        }

        warehouse_field.refresh();


        // Fetch batch numbers based on the selected item code and warehouse
        fetch_batch_numbers_aa_test(selected_item_code).then(batches => {
            // Format batch options to include batch_id and batch_qty
            let batch_options = batches.map(batch => `${batch.batch_id} (Qty: ${batch.batch_qty})`).join('\n');

            // Update batch_no field options
            batch_no_field.df.options = batch_options;
            batch_no_field.refresh();
        }).catch(err => {
            frappe.msgprint(__('Error fetching batch numbers: ') + err.message);
        });
    });

    d.show();
}

function fetch_batch_numbers_aa_test(item_code) {
    return new Promise((resolve, reject) => {
        frappe.call({
            method: 'omsteel_test_001.omsteel_test_001.production_items_table.fetch_batch_numbers',
            args: {
                item_code: item_code
            },
            callback: function(r) {
                if (r.message) {
                    resolve(r.message);
                } else {
                    resolve([]);
                }
            },
            error: function(err) {
                reject(err);
            }
        });
    });
}

function fetch_batch_data_aa_test(item_code, warehouse, batch_id) {
    frappe.call({
        method: 'omsteel_test_001.omsteel_test_001.production_items_table.get_batch_data',
        args: {
            item_code: item_code,
            warehouse: warehouse,
            batch_id: batch_id
        },
        callback: function(r) {
            if (r.message) {
                // Format the batch data into a string
                let batch_data_str = r.message.map(batch => {
                    return `Name: ${batch.batch_name}, Batch ID: ${batch.batch_id}, Batch Quantity: ${batch.batch_qty}`;
                }).join('\n');

//                // Display the batch data using frappe.msgprint
//                frappe.msgprint({
//                    title: __('Batch Details'),
//                    indicator: 'green',
//                    message: `<pre>${batch_data_str}</pre>`
//                });
            } else {
                frappe.msgprint(__('No batch data found.'));
            }
        },
        error: function(err) {
            frappe.msgprint(__('Error retrieving batch data: ') + err.message);
        }
    });
}

function fetch_quantity_aa_test(frm, item_code, warehouse, batch_no) {
    // Find the item in the items table
    let item = frm.doc.items.find(i => i.item_code === item_code);

    if (item) {
        // Fetch batch and serial number details
        select_batch_and_serial_no_aa_test(frm, item, warehouse, batch_no).then(() => {
//            frappe.msgprint(__('Batch and serial number details fetched successfully'));
        }).catch(err => {
            frappe.msgprint(__('Error fetching batch and serial number details: ') + err.message);
        });
    } else {
        frappe.msgprint(__('Item not found in the table'));
    }
}

function select_batch_and_serial_no_aa_test(frm, item, warehouse, batch_no) {
    return new Promise((resolve, reject) => {
        frappe.db.get_value("Item", item.item_code, ["has_batch_no", "has_serial_no"]).then((r) => {
            if (r.message && (r.message.has_batch_no || r.message.has_serial_no)) {
                item.has_serial_no = r.message.has_serial_no;
                item.has_batch_no = r.message.has_batch_no;
                item.type_of_transaction = item.s_warehouse ? "Outward" : "Inward";

                new erpnext.BatchPackageSelectorAA_test(frm, item, (r) => {
                    if (r) {
                        frappe.model.set_value(item.doctype, item.name, {
                            serial_and_batch_bundle: r.name,
                            use_serial_batch_fields: 0,
                            basic_rate: r.avg_rate,
                            qty: Math.abs(r.total_qty) / flt(item.conversion_factor || 1, precision("conversion_factor", item)),
                        });
                        resolve();
                    } else {
                        reject(new Error('Failed to fetch serial and batch package details'));
                    }
                });
            } else {
                reject(new Error('Item does not have batch or serial numbers'));
            }
        }).catch(err => {
            reject(err);
        });
    });
}








// =============  Class  Define the BatchPackageSelector class ================

erpnext.BatchPackageSelectorAA_test = class BatchPackageSelector {
    constructor(frm, item, callback) {
        this.frm = frm;
        this.item = item;
        this.qty = item.qty;
        this.callback = callback;
        this.bundle = this.item?.is_rejected
            ? this.item.rejected_serial_and_batch_bundle
            : this.item.serial_and_batch_bundle;

        this.make();
        this.render_data();
    }




    make() {
        let label = __("Batch Nos");
        let primary_label = this.bundle ? __("Update") : __("Add");
        primary_label += " " + label;

        this.dialog = new frappe.ui.Dialog({
            title: this.item?.title || primary_label,
            fields: this.get_dialog_fields(),
            primary_action_label: primary_label,
            primary_action: () => this.update_bundle_entries(),
            secondary_action_label: __("Edit Full Form (*)"),
            secondary_action: () => this.edit_full_form(),
            on_form_render: () => {
                // Trigger initial calculation when the dialog is rendered
                this.get_calc_qty_info();

                // Attach event handlers
                this.dialog.get_field("qty").df.onchange = () => this.get_calc_qty_info();
                this.dialog.get_field("scan_batch_no").df.onchange = () => this.get_calc_qty_info();
                this.dialog.get_field("entries").grid.on("data-change", () => this.get_calc_qty_info());


                // Ensure the Enter key doesn't trigger form submission
                this.dialog.get_field("scan_batch_no").$input.off('keydown').on('keydown', function(e) {
                    if (e.which === 13) {
                        e.preventDefault();
                    }
                });


            }


        });

//        // event handler to ignore Enter key for scan_batch_no field
//        this.dialog.get_field("scan_batch_no").$input.on('keypress', function(e) {
//            if (e.which === 13) {
//                e.preventDefault();
//            }
//        });


        this.dialog.get_field("scan_batch_no").$input.off('keydown').on('keydown', function(e) {
                    if (e.which === 13) {
                        e.preventDefault();
                    }
        });


        this.dialog.show();

        // Initialize fields
        let qty = this.item.stock_qty || this.item.transfer_qty || this.item.qty;

        if (this.item?.is_rejected) {
            qty = this.item.rejected_qty;
        }

        qty = Math.abs(qty);
        if (qty > 0) {
            this.dialog.set_value("qty", qty).then(() => {
                if (this.item.batch_no && !this.item.serial_and_batch_bundle) {
                    this.dialog.set_value("scan_batch_no", this.item.batch_no);
                    frappe.model.set_value(this.item.doctype, this.item.name, "batch_no", "");
                }

                this.dialog.fields_dict.entries.grid.refresh();
            });
        }
    }




    get_dialog_fields() {
        let fields = [
            {
                fieldtype: "Data",
                options: "Barcode",
                fieldname: "scan_batch_no",
                label: __("Scan Batch No"),
//                onchange: () => this.scan_barcode_data(),
                onchange: () => {
                    this.scan_barcode_data();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                },
            },

            {
                fieldtype: "Link",
                fieldname: "warehouse",
                label: __("Warehouse"),
                read_only: 1,
                options: "Warehouse",
                default: this.get_warehouse(),
                onchange: () => {
                    this.item.warehouse = this.dialog.get_value("warehouse");
                    this.get_auto_data();
                },
                get_query: () => {
                    return {
                        filters: {
                            is_group: 0,
                            company: this.frm.doc.company,
                        },
                    };
                },
            },
            {
                fieldtype: "Float",
                fieldname: "qty",
                label: __("Qty to Fetch"),
//                onchange: () => this.get_auto_data(),
                onchange: () => {
                    this.get_auto_data();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                },
                hidden: 1,
                read_only: 1
            },


            {
                fieldtype: "Column Break",
            },

            {
                fieldtype: 'Float',
                fieldname: 'calc_qty',
                label: __('Calc Qty'),
//                onchange: () => this.get_auto_data(),
                onchange: () => {
                    this.get_auto_data();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                },
                read_only: 1
            },
            {
                fieldtype: 'Button',
                fieldname: 'remove_all_data_table',
                label: __('Remove All Data Table'),
                click: () => this.clear_all_entries(),
//                click: () => {
//                    this.clear_all_entries();
////                    this.update_difference_qty();
////                    this.update_difference_qty_2();
//                },
//                read_only: 1,
            },
            {
                fieldtype: 'Float',
                fieldname: 'difference_qty',
                label: __('Difference Qty'),
                hidden: 1,
                read_only: 1,
            },
            {
                fieldtype: 'Float',
                fieldname: 'difference_qty_2',
                label: __('Difference Qty 2'),
                read_only: 0,
                hidden: 1,
            },
            {
                fieldtype: 'Float',
                fieldname: 'difference_qty_the_last_child',
                label: __('Difference Qty The Last Child'),
                read_only: 0,
                hidden: 1,
            },
            {
                fieldtype: 'Float',
                fieldname: 'update_qty_the_last_child',
                label: __('Update Qty The Last Child Manual'),
                read_only: 0,
                hidden: 1,
//                onchange: () => this.update_last_child_qty()
                onchange: () => {
                    this.update_last_child_qty();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                },
            },

            {
                fieldtype: 'Button',
                fieldname: 'update_difference_qty_2_button',
                label: __('Automatically Update the Difference Quantity'),
                click: () => {
                    this.update_difference_qty_change();
                    this.update_difference_qty();
                    this.update_last_child_qty();
                    this.update_last_child_qty_2();
                    this.calculate_qty();

                },
//                click: () => this.update_difference_qty_2(),
//                read_only: 1,
                hidden: 1,
            },

            {
                fieldtype: "Section Break",
            },
            {
                fieldname: "entries",
                fieldtype: "Table",
                allow_bulk_edit: true,
//                allow_bulk_edit: false,
                data: [],
//                fields: this.get_dialog_table_fields(),
                fields: this.get_dialog_table_fields().map(field => {
//                    field.read_only = true;
                    return field;
                }),
//                onchange: () => {
//                    this.update_difference_qty();
//                    this.update_difference_qty_2();
//                },
                onload: () => {
                    this.setup_table_change_listeners();
                }

            }

        ];

        return fields;
    }




            //  Method to set up change listeners
            setup_table_change_listeners() {
                let table = this.dialog.get_field('entries').grid;

                table.fields.forEach(field => {
                    field.$input.on('change', () => {
                        this.update_difference_qty();
                        this.update_difference_qty_2();
                        this.update_difference_qty_3();
                    });
                });
            }


    calculate_qty() {
        let total_qty = 0;
        const rows = this.dialog.get_field("entries").grid.get_data();
        rows.forEach(row => {
            total_qty += row.qty || 0;
        });
//        frappe.msgprint("Total Quantity Calculated: " + total_qty);
        this.dialog.set_value("calc_qty", total_qty);

//        ----------------------------
//        // Check if calc_qty matches qty
//        const qty_to_fetch = this.dialog.get_value("qty");
//        if (total_qty === qty_to_fetch) {
//            frappe.show_alert({
//                message: __('The calculated quantity matches the required quantity.'),
//                indicator: 'green'
//            });
//        } else {
//            frappe.show_alert({
//                message: __('The calculated quantity does not match the required quantity.'),
//                indicator: 'red'
//            });
//        }
//      ---------------------------------

        this.update_difference_qty_2();
        this.update_difference_qty_3();

    }






    update_last_child_qty() {
        const new_qty = this.dialog.get_value('update_qty_the_last_child');

        if (new_qty !== null && new_qty !== undefined) {
            let entries = this.dialog.get_field('entries').grid.get_data();

            if (entries.length > 0) {
                let last_row = entries[entries.length - 1];
                last_row.qty = new_qty;
                this.dialog.get_field('entries').grid.refresh();
            }

            this.calculate_qty();
            this.update_difference_qty();
            this.update_difference_qty_2();
            this.update_difference_qty_3();
        }
    }




//    update_last_child_qty() {
//        const new_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//
//        let entries = this.dialog.get_field('entries').grid.get_data();
//
//        if (entries.length > 0) {
//            let last_row = entries[entries.length - 1];
//            last_row.qty = new_qty;
//
//            this.dialog.get_field('entries').grid.refresh();
//        }
//    }




    update_last_child_qty_2() {
        let new_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;

        let entries = this.dialog.get_field('entries').grid.get_data();

        if (entries.length > 0) {
            let last_row = entries[entries.length - 1];
            last_row.qty = new_qty;

            this.dialog.get_field('entries').grid.refresh();
        }


        const qty = parseFloat(this.dialog.get_value('qty')) || 0;
        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;
        const difference_qty = calc_qty - qty;

//        this.dialog.set_value('difference_qty', difference_qty);
        this.dialog.set_value('difference_qty', 0);
        this.dialog.get_field('difference_qty').refresh();

    }


//    update_difference_qty_change() {
//        const difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//        let entries = this.dialog.get_field('entries').grid.get_data();
//
//        let total_qty = 0;
//        if (entries.length > 0) {
//            total_qty = entries.reduce((sum, row) => sum + (parseFloat(row.qty) || 0), 0);
//        }
//
//        this.dialog.set_value('difference_qty_2', total_qty);
//
//        if (difference_qty <= 0) {
//            if (entries.length > 0) {
//                entries.pop();
//
//                this.dialog.get_field('entries').grid.set_data(entries);
//                this.dialog.get_field('entries').grid.refresh();
//            }
//        }
//
//    }




    update_difference_qty_change() {
        const difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;

        if (difference_qty <= 0) {
            frappe.msgprint("Negative or Zero Value")
        }

    }


//    clear_all_entries() {
//        let table_field = this.dialog.get_field('entries');
//
//        table_field.df.data = [];
//        table_field.grid.refresh();
//
//        this.calculate_qty();
//        this.update_difference_qty();
//        this.update_difference_qty_2();
//    }




    clear_all_entries() {
        let table_field = this.dialog.get_field('entries');
        table_field.df.data = [];
        table_field.grid.refresh();

        this.calculate_qty();
        this.update_difference_qty();
        this.update_difference_qty_2();
        this.update_difference_qty_3();
    }




//    update_difference_qty() {
//        const qty_to_fetch = parseFloat(this.dialog.get_value('qty')) || 0;
//        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;
//
////        const difference = qty_to_fetch - calc_qty;
//        const difference = ( calc_qty - qty_to_fetch );
//
//        this.dialog.set_value('difference_qty', difference);
//    }




      update_difference_qty() {
            const qty_to_fetch = parseFloat(this.dialog.get_value('qty')) || 0;
            const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;
            const diff_qty = parseFloat(this.dialog.get_value('difference_qty_the_last_child')) || 0;

    //        const difference = qty_to_fetch - calc_qty;
//            const difference = ( calc_qty - qty_to_fetch );

            const difference_var = ( calc_qty - qty_to_fetch );
            const difference = ( diff_qty - difference_var );

            this.dialog.set_value('difference_qty', difference);
        }



    update_difference_qty_2() {
//        const calc_difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;

        let entries = this.dialog.get_field('entries').grid.get_data();
        let total_qty = 0;

        if (entries.length > 0) {
            total_qty = entries.reduce((sum, row) => sum + (parseFloat(row.qty) || 0), 0);
        }

        this.dialog.set_value('difference_qty_2', total_qty);

    }








    update_difference_qty_3() {
//        const calc_difference_qty = parseFloat(this.dialog.get_value('difference_qty')) || 0;
//        const calc_qty = parseFloat(this.dialog.get_value('calc_qty')) || 0;


        let entries = this.dialog.get_field('entries').grid.get_data();

        let last_qty = 0;

        if (entries.length > 0) {
            last_qty = parseFloat(entries[entries.length - 1].qty) || 0;
        }

        this.dialog.set_value('difference_qty_the_last_child', last_qty);

    }



    get_dialog_table_fields() {
        return [
            {
                fieldtype: "Link",
                options: "Batch",
                fieldname: "batch_no",
                label: __("Batch No"),
                in_list_view: 1,
                get_query: () => {
                    let is_inward = false;
                    if (
                        (["Purchase Receipt", "Purchase Invoice"].includes(this.frm.doc.doctype) &&
                            !this.frm.doc.is_return) ||
                        (this.frm.doc.doctype === "Stock Entry" &&
                            this.frm.doc.purpose === "Material Receipt")
                    ) {
                        is_inward = true;
                    }

                    return {
                        query: "erpnext.controllers.queries.get_batch_no",
                        filters: {
                            item_code: this.item.item_code,
                            warehouse: this.item.s_warehouse || this.item.t_warehouse || this.item.warehouse,
                            is_inward: is_inward,
                        },
                    };
                },
                onchange: () => {
                    this.fetch_batch_data_aaa();
                    this.calculate_qty();

//                    this.update_difference_qty();
//                    this.update_difference_qty_2();
                },
            },
            {
                fieldtype: "Float",
                fieldname: "qty",
                label: __("Quantity - Total"),
                in_list_view: 1,
                default: 0,
                onchange: () => {
                    this.calculate_qty();
                    this.update_difference_qty();
                    this.update_difference_qty_2();
                    this.update_difference_qty_3();
                }

            },
            {
                fieldtype: "Data",
                fieldname: "name",
                label: __("Name"),
                hidden: 0,
            },
        ];
    }



    fetch_batch_data_aaa() {
        const { batch_no, warehouse } = this.dialog.get_values();
        if (batch_no) {
            frappe.call({
                method: 'omsteel_test_001.omsteel_test_001.production_items_table.get_batch_data',
                args: {
                    item_code: this.item.item_code,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                    batch_id: batch_no
                },
                callback: function(r) {
                    if (r.message) {
                        // Format the batch data into a string
                        let batch_data_str = r.message.map(batch => {
                            return `Name: ${batch.batch_name}, Batch ID: ${batch.batch_id}, Batch Quantity: ${batch.batch_qty}`;
                        }).join('\n');

                        // Display the batch data using frappe.msgprint
                        frappe.msgprint({
                            title: __('Batch Details'),
                            indicator: 'green',
                            message: `<pre>${batch_data_str}</pre>`
                        });
                    } else {
                        frappe.msgprint(__('No batch data found.'));
                    }
                },
                error: function(err) {
                    frappe.msgprint(__('Error retrieving batch data: ') + err.message);
                }
            });
        }
    }

    get_auto_data() {
        let { qty, based_on } = this.dialog.get_values();

        if (this.item.serial_and_batch_bundle || this.item.rejected_serial_and_batch_bundle) {
            if (this.qty && qty === Math.abs(this.qty)) {
                return;
            }
        }

        if (this.item.batch_no) {
            return;
        }

        if (!based_on) {
            based_on = "FIFO";
        }

        if (qty) {
            frappe.call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_auto_data",
                args: {
                    item_code: this.item.item_code,
                    warehouse: this.item.warehouse || this.item.s_warehouse,
                    has_batch_no: this.item.has_batch_no,
                    qty: qty,
                    based_on: based_on,
                },
                callback: (r) => {
                    if (r.message) {
                        this.dialog.fields_dict.entries.df.data = r.message;
                        this.dialog.fields_dict.entries.grid.refresh();
                    }
                },
            });
        }
    }





    scan_barcode_data() {
    const { scan_batch_no } = this.dialog.get_values();

        if (scan_batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.is_serial_batch_no_exists",
                args: {
                    item_code: this.item.item_code,
                    type_of_transaction: this.item.type_of_transaction,
                    batch_no: scan_batch_no,
                },
                callback: (r) => {
////                    this.update_batch_no();
                    this.update_batch_no_bb();
////                    this.fetch_batch_qty(scan_batch_no, warehouse);
                },
            });
        }

        this.calculate_qty();
    }

    fetch_batch_qty(batch_no, warehouse) {
        frappe.call({
            method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
            args: {
                batch_no: batch_no,
                warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
            },
            callback: (res) => {
                if (res.message) {
                    let batch_qty = res.message;
                    let entries = this.dialog.fields_dict.entries.df.data;
                    let existing_entry = entries.find((entry) => entry.batch_no === batch_no);

                    if (existing_entry) {
                        existing_entry.qty = batch_qty;
                    } else {
                        entries.push({
                            batch_no: batch_no,
                            qty: batch_qty,
                        });
                    }

                    this.dialog.fields_dict.entries.grid.refresh();
                    this.dialog.fields_dict.scan_batch_no.set_value("");
                } else {
                    frappe.msgprint(__('No quantity found for the batch.'));
                }
            },
        });
    }






    update_batch_no_bb() {
        const { scan_batch_no, warehouse } = this.dialog.get_values();

        if (scan_batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
                args: {
                    batch_no: scan_batch_no,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                },
                callback: (res) => {
                    if (res.message) {
                        let batch_qty = res.message;
                        let entries = this.dialog.fields_dict.entries.df.data;
                        let existing_entry = entries.find((entry) => entry.batch_no === scan_batch_no);

                        if (existing_entry) {
//                            frappe.msgprint(__('Batch No already exists in the table.'));

                            frappe.show_alert({
                                message: __('Batch No already exists in the table.'),
                                indicator: 'red'
                            });

                            this.dialog.fields_dict.scan_batch_no.set_value("");
                        } else {
                            entries.push({
                                batch_no: scan_batch_no,
                                qty: batch_qty,
                            });

                            this.dialog.fields_dict.entries.grid.refresh();
                            this.dialog.fields_dict.scan_batch_no.set_value("");
                        }
                    } else {
//                        frappe.msgprint(__('No quantity found for the batch.'));
                        frappe.show_alert({
                                message: __('No quantity found for the batch.'),
                                indicator: 'red'
                        });
                    }
                },
            });
        }
    }




    update_batch_no() {
        const { scan_batch_no } = this.dialog.get_values();

        if (scan_batch_no) {
            let existing_row = this.dialog.fields_dict.entries.df.data.filter((d) => {
                if (d.batch_no === scan_batch_no) {
                    return d;
                }
            });

            if (existing_row?.length) {
                existing_row[0].qty += 1;
            } else {
                this.dialog.fields_dict.entries.df.data.push({
                    batch_no: scan_batch_no,
                    qty: 1,
                });
            }

            this.dialog.fields_dict.scan_batch_no.set_value("");
        }

        this.dialog.fields_dict.entries.grid.refresh();
    }





    update_bundle_entries() {
        let entries = this.dialog.get_values().entries;
        let warehouse = this.dialog.get_value("warehouse");

        if ((entries && !entries.length) || !entries) {
            frappe.throw(__("Please add at least one Batch No"));
        }

        if (!warehouse) {
            frappe.throw(__("Please select a Warehouse"));
        }

        // Calculate total quantity
        let total_qty = 0;
        entries.forEach(row => {
            total_qty += row.qty || 0;
        });

        // Get the value of qty to fetch
        const qty_to_fetch = this.dialog.get_value("qty");

//      ---------------------------------
//        // Check if calc_qty matches qty_to_fetch
//        if (total_qty !== qty_to_fetch) {
//            frappe.show_alert({
//                message: __('The calculated quantity does not match the required quantity.'),
//                indicator: 'red'
//            });
//            return;
//        } else {
//            frappe.show_alert({
//                message: __('The calculated quantity matches the required quantity.'),
//                indicator: 'green'
//            });
//        }
//      ---------------------------------

        frappe
            .call({
                method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.add_serial_batch_ledgers",
                args: {
                    entries: entries,
                    child_row: this.item,
                    doc: this.frm.doc,
                    warehouse: warehouse,
                },
            })
            .then((r) => {
                this.callback && this.callback(r.message);
                this.frm.save();
                this.dialog.hide();
            });
    }




    edit_full_form() {
        let bundle_id = this.item.serial_and_batch_bundle;
        if (!bundle_id) {
            let _new = frappe.model.get_new_doc("Serial and Batch Bundle", null, null, true);

            _new.item_code = this.item.item_code;
            _new.warehouse = this.get_warehouse();
            _new.has_batch_no = this.item.has_batch_no;
            _new.type_of_transaction = this.item.type_of_transaction;
            _new.company = this.frm.doc.company;
            _new.voucher_type = this.frm.doc.doctype;
            bundle_id = _new.name;
        }

        frappe.set_route("Form", "Serial and Batch Bundle", bundle_id);
        this.dialog.hide();
    }

    get_warehouse() {
        return this.item?.type_of_transaction === "Outward"
            ? this.item.warehouse || this.item.s_warehouse
            : this.item.warehouse || this.item.t_warehouse;
    }

    render_data() {
        if (this.bundle || this.frm.doc.is_return) {
            frappe
                .call({
                    method: "erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_serial_batch_ledgers",
                    args: {
                        item_code: this.item.item_code,
                        name: this.bundle,
                        voucher_no: !this.frm.is_new() ? this.item.parent : "",
                        child_row: this.frm.doc.is_return ? this.item : "",
                    },
                })
                .then((r) => {
                    if (r.message) {
                        this.set_data(r.message);
                    }
                });
        }
    }

    set_data(data) {
        data.forEach((d) => {
            d.qty = Math.abs(d.qty);
            d.name = d.child_row || d.name;
            this.dialog.fields_dict.entries.df.data.push(d);
        });

        this.dialog.fields_dict.entries.grid.refresh();
    }

    fetch_batch_qty() {
        const { batch_no, warehouse } = this.dialog.get_values();
        if (batch_no) {
            frappe.call({
                method: "erpnext.stock.doctype.batch.batch.get_batch_qty",
                args: {
                    batch_no: batch_no,
                    warehouse: warehouse || this.item.warehouse || this.item.s_warehouse,
                },
                callback: (res) => {
                    if (res.message) {
                        let batch_qty = res.message;
                        let entries = this.dialog.fields_dict.entries.df.data;
                        let existing_entry = entries.find((entry) => entry.batch_no === batch_no);

                        if (existing_entry) {
                            existing_entry.qty = batch_qty;
                        } else {
                            entries.push({
                                batch_no: batch_no,
                                qty: batch_qty,
                            });
                        }

                        this.dialog.fields_dict.entries.grid.refresh();
                    }
                },
            });
        }
    }
};






//   ==== END Fetch data from items table - A - Select Batch Method Update (3) Material Transfer ====
// ===============================================================
// ===============================================================














// ===============================================================
// ===============================================================
//   ==== START Search for the voucher_no in the Serial and Batch Bundle DocType based on the given Batch No. ====


frappe.listview_settings['Stock Entry'] = {
    onload: function(listview) {

        const icon = `
//            <span style="" >
            <span style="cursor: pointer;" title="Search by Batch No.">
                <i class="fa fa-cogs" style="color: rgb(39, 68, 114); font-size: 25px;" aria-hidden="true"></i>
            </span>
        `;


//        listview.page.add_action_icon('fa fa-cog', function() {
//        listview.page.add_action_icon('reload', function() {
        listview.page.add_action_icon(icon, function() {
            frappe.prompt([
                {
                    fieldname: 'batch_no',
                    label: 'Batch No',
                    fieldtype: 'Data',
                    reqd: 1
                }
            ],
            function(data) {
                frappe.call({
                    method: 'omsteel_test_001.omsteel_test_001.production_items_table.get_voucher_no_by_batch',
                    args: {
                        batch_no: data.batch_no
                    },
                    callback: function(r) {
                        if (r.message && r.message.length > 0) {
                            listview.filter_area.add([
                                ['Stock Entry', 'name', 'in', r.message]
                            ]);
                            listview.refresh();
                        } else {
                            frappe.msgprint(__('No Stock Entries found for this Batch No.'));
                        }
                    }
                });
            },
            'Search by Batch No',
            'Search');
        });
    }
};




//   ==== END Search for the voucher_no in the Serial and Batch Bundle DocType based on the given Batch No. ====
// ===============================================================
// ===============================================================
// ===============================================================
// ===============================================================
// ===============================================================




// ------------------------------------------------
//
//
////// ======= Stock Reconciliation A_001 ==================
////
////frappe.ui.form.on('Stock Reconciliation', {
////    refresh: function(frm) {
////        frm.add_custom_button('إظهار الباتش', function() {
////            frm.doc.items.forEach(function(item) {
////                frappe.model.set_value(item.doctype, item.name, 'use_serial_batch_fields', true);
////            });
////            frm.refresh_field('items');
////        });
////    },
////    onload: function(frm) {
////        frm.add_custom_button('إظهار الباتش', function() {
////            frm.doc.items.forEach(function(item) {
////                frappe.model.set_value(item.doctype, item.name, 'use_serial_batch_fields', true);
////            });
////            frm.refresh_field('items');
////        });
////    }
////});
////
////// ======= Stock Reconciliation A_001 ==================
//
//
////// =========== Stock Reconciliation A_012 ===========
////
////frappe.ui.form.on('Stock Reconciliation', {
////    before_save: function(frm) {
////        frm.doc.items.forEach(function(item) {
////            frappe.model.set_value(item.doctype, item.name, 'use_serial_batch_fields', 1);
////            if (item.valuation_rate == 0) {
////                frappe.model.set_value(item.doctype, item.name, 'valuation_rate', 1);
////            } else {
////                frappe.model.set_value(item.doctype, item.name, 'valuation_rate', item.valuation_rate + 0.01);
////            }
////        });
////        frm.refresh_field('items');
////    }
////});
////
////// =========== Stock Reconciliation A_012 ===========
//
// ------------------------------------------------












// ===============================================================
// ===============================================================
// ===============================================================





//// This function is triggered when the 'qty' field (quantity) on the Work Order form changes.
//
//frappe.ui.form.on('Work Order', {
//    qty: function(frm) {
//        if (!frm.doc.__islocal) {
//            frappe.call({
//                method: "omsteel_test_001.overrides.work_order.run_set_required_items",
//                args: {
//                    work_order_name: frm.doc.name
//                },
//                callback: function(r) {
//                    if (!r.exc) {
//                        frm.reload_doc();
//                    }
//                }
//            });
//        }
//    }
//});



// This function is triggered after the Work Order form has been successfully saved.

frappe.ui.form.on("Work Order", {
    after_save: function(frm) {
        frappe.call({
            method: "omsteel_test_001.overrides.work_order.run_set_required_items",
            args: {
                work_order_name: frm.doc.name
            },
            callback: function(r) {
                if (!r.exc) {
                    frm.reload_doc();
                }
            }
        });
    }
});








// ===============================================================
// ===============================================================
// ===============================================================











// ===============================================================
// ===============================================================
// ===============================================================





// ========================================================================
// ========================================================================
// ======================  Generate Batches & Serials Stock Entry "Manufacture" ========================
// ========= START Generate Batches & Serials Stock Entry "Manufacture" ===========






frappe.ui.form.on('Stock Entry', {
    refresh: function(frm) {
        if (
            frm.doc.docstatus === 0 &&
            frm.doc.stock_entry_type === 'Manufacture' &&
            frm.doc.bom_check
        ) {
            frm.add_custom_button(__('🔁 Generate Batch & Serial'), function() {
                frappe.call({
                    method: "omsteel_test_001.omsteel_test_001.production_items_table.create_batches_for_stock_entry",
                    args: {
                        docname: frm.doc.name
                    },
                    callback: function(r) {
                        if (!r.exc) {
                            // frappe.msgprint(__('Batches created successfully'));

                            frappe.show_alert({
                                message: __('Batches created successfully'),
                                indicator: 'green'
                            });

                            frm.reload_doc();
                        }
                    }
                });
            }).addClass('btn-primary').css({
                'background-color': '#563627',
                'color': 'white',
                'font-weight': 'bold'
            });
        }
    }
});






// =======  END  Generate Batches & Serials Stock Entry "Manufacture"  ========
// ========================================================================
// ========================================================================





// ===============================================================
// ===============================================================
// ===============================================================




// ========================================================================
// ========================================================================
// =======  START batch_scanner_input "Stock Entry"  ========











frappe.ui.form.on('Stock Entry', {


    onload_post_render: function(frm) {
        if (frm.fields_dict["batch_scanner_input"] && frm.fields_dict["batch_scanner_input"].$input) {
            frm.fields_dict["batch_scanner_input"].$input.off('keydown.batch_enter');

            frm.fields_dict["batch_scanner_input"].$input.on('keydown.batch_enter', function(e) {
                if (e.which === 13) {
                    e.preventDefault();
                }
            });
        }
    },

    refresh: function(frm) {
        if (frm.doc.stock_entry_type !== "Material Transfer") return;

        if (!frm.custom_buttons_attached) {
            let $field_wrapper = frm.fields_dict['batch_scanner_input'].$wrapper;
            $field_wrapper.css('position', 'relative');

            let scan_btn_html = `
                <a class="btn-open no-decoration" title="Scan" id="btn_scan_batch"
                   style="position: absolute; left: 5px; top: 70%; transform: translateY(-50%); cursor: pointer;">
                    <svg class="icon icon-sm" aria-hidden="true">
                        <use href="#icon-scan"></use>
                    </svg>
                </a>`;

            $field_wrapper.append(scan_btn_html);

            $field_wrapper.find('#btn_scan_batch').on('click', function() {
                frappe.show_alert({
                    message: "جاهز لمسح الباركود",
                    indicator: 'blue'
                });

                frm.fields_dict['batch_scanner_input'].$input.focus();
            });


            frm.fields_dict["batch_scanner_input"].$input.off('keydown').on('keydown', function(e) {
                if (e.which === 13) {
                    e.preventDefault();
                }
            });



            frm.custom_buttons_attached = true;
        }

        setup_batch_input_enter_key(frm);
    },

    batch_scanner_input: function(frm) {
        if (!frm.doc.batch_scanner_input || frm.doc.batch_scanner_input.trim() === '') return;
        if (frm.is_processing_batch) return;

        frm.is_processing_batch = true;
        let batch_no = frm.doc.batch_scanner_input.trim();

        frappe.call({
            method: "omsteel_test_001.omsteel_test_001.production_items_table.get_batch_item_details_type_mt",
            args: {
                batch_no: batch_no,
                company: frm.doc.company,
                stock_entry_name: frm.doc.__islocal ? null : frm.doc.name
            },
            freeze: true,
            freeze_message: __('جاري جلب بيانات الباتش...'),
            callback: function(r) {
                frm.is_processing_batch = false;

                if (r.message) {
                    let data = r.message;

                    if (data.no_stock) {
                        frappe.msgprint({
                            title: __('تنبيه'),
                            message: __('لا يوجد رصيد متاح للباتش {0}<br>الصنف: {1}', [batch_no, data.item_code]),
                            indicator: 'orange'
                        });
                        frm.set_value("batch_scanner_input", "");
                        return;
                    }

                    if (data.multiple_warehouses && data.warehouses) {
                        show_warehouse_selection_dialog(frm, data, batch_no);
                    } else if (data.single_warehouse) {
                        set_batch_data(frm, data, batch_no, true);
                    } else {
                        set_batch_data(frm, data, batch_no, false);
                    }
                }
            },
            error: function(r) {
                frm.is_processing_batch = false;
                frappe.msgprint(__('فشل في جلب بيانات الباتش'));
                frm.set_value("batch_scanner_input", "");
            }
        });
    },

    btn_add_batch_item: function(frm) {
        if (!frm.batch_scanner_item) {
            frappe.show_alert({
                message: "من فضلك امسح باركود الباتش أولاً",
                indicator: 'red'
            });
            return;
        }

        if (!frm.doc.to_warehouse) {
            frappe.msgprint(__('من فضلك حدد المخزن المستهدف (To Warehouse) أولاً'));
            return;
        }

        let qty = frm.doc.batch_scanner_qty;

        if (!qty || qty <= 0) {
            frappe.msgprint(__('من فضلك أدخل كمية صحيحة'));
            return;
        }

        let child = frm.add_child("items");

        frappe.model.set_value(child.doctype, child.name, "item_code", frm.batch_scanner_item.item_code);
        frappe.model.set_value(child.doctype, child.name, "s_warehouse", frm.doc.batch_scanner_warehouse);
        frappe.model.set_value(child.doctype, child.name, "t_warehouse", frm.doc.to_warehouse);
        frappe.model.set_value(child.doctype, child.name, "qty", qty);
        frappe.model.set_value(child.doctype, child.name, "uom", frm.batch_scanner_item.stock_uom);

        frappe.model.set_value(child.doctype, child.name, "use_serial_batch_fields", 1);
        frappe.model.set_value(child.doctype, child.name, "batch_no", frm.batch_scanner_current_batch);

        frm.refresh_field("items");

        clear_scanner_data(frm);

        frappe.show_alert({
            message: 'تم إضافة الصنف بنجاح',
            indicator: 'green'
        });
    },

    validate: function(frm) {
        if (frm.doc.stock_entry_type !== "Material Transfer") return;

        let cleaned_items = frm.doc.items.filter(row => row.item_code);

        if (cleaned_items.length !== frm.doc.items.length) {
            frm.clear_table("items");
            cleaned_items.forEach(row => {
                let child = frm.add_child("items");
                Object.keys(row).forEach(key => {
                    if (key !== 'name' && key !== '__islocal') {
                        frappe.model.set_value(child.doctype, child.name, key, row[key]);
                    }
                });
            });
            frm.refresh_field("items");
        }

        clear_scanner_data(frm);
    }
});

function setup_batch_input_enter_key(frm) {
    if (frm.fields_dict['batch_scanner_input'] && frm.fields_dict['batch_scanner_input'].$input) {
        frm.fields_dict['batch_scanner_input'].$input.off('keypress.batch_enter');

        frm.fields_dict['batch_scanner_input'].$input.on('keypress.batch_enter', function(e) {
            if (e.which === 13 && frm.batch_scanner_item && frm.doc.batch_scanner_warehouse) {
                e.preventDefault();
                frm.trigger('btn_add_batch_item');
            }
        });
    }
}

function show_warehouse_selection_dialog(frm, data, batch_no) {

    if (frm._batch_dialog_open) return;
        frm._batch_dialog_open = true;

    let dialog = new frappe.ui.Dialog({
        title: __('اختر المخزن'),
        fields: [
            {
                fieldname: 'warehouse_info',
                fieldtype: 'HTML',
                options: `<div style="margin-bottom: 15px; padding: 10px; background-color: #f8f9fa; border-radius: 5px;">
                    <strong>الصنف:</strong> ${data.item_code}<br>
                    <strong>اسم الصنف:</strong> ${data.item_name || ''}<br>
                    <strong>الباتش:</strong> ${batch_no}<br>
                    <strong>وحدة القياس:</strong> ${data.stock_uom}
                </div>`
            },
            {
                fieldname: 'warehouse',
                label: __('المخزن'),
                fieldtype: 'Select',
                options: data.warehouses.map(w => w.warehouse),
                reqd: 1,
                onchange: function() {
                    let selected_wh = dialog.get_value('warehouse');
                    let wh_data = data.warehouses.find(w => w.warehouse === selected_wh);
                    if (wh_data) {
                        dialog.set_value('available_qty', wh_data.qty);
                        dialog.set_value('qty', wh_data.qty);
                    }
                }
            },
            {
                fieldname: 'available_qty',
                label: __('الكمية المتاحة'),
                fieldtype: 'Float',
                read_only: 1
            },
            {
                fieldname: 'qty',
                label: __('الكمية المطلوبة'),
                fieldtype: 'Float',
                reqd: 1
            }
        ],
        primary_action_label: __('تأكيد'),
        primary_action: function(values) {
            let selected_wh = data.warehouses.find(w => w.warehouse === values.warehouse);

            if (values.qty > selected_wh.qty) {
                frappe.msgprint(__('الكمية المطلوبة أكبر من الكمية المتاحة'));
                return;
            }

            let batch_data = {
                item_code: data.item_code,
                item_name: data.item_name,
                warehouse: selected_wh.warehouse,
                qty: values.qty,
                stock_uom: data.stock_uom
            };

            set_batch_data(frm, batch_data, batch_no, false);
            dialog.hide();
        }

    });

    dialog.onhide = function() {
        frm._batch_dialog_open = false;
    };


    dialog.set_value('warehouse', data.warehouses[0].warehouse);
    dialog.set_value('available_qty', data.warehouses[0].qty);
    dialog.set_value('qty', data.warehouses[0].qty);

    dialog.show();
}

function set_batch_data(frm, data, batch_no, is_single_warehouse) {
    frm.batch_scanner_item = data;
    frm.batch_scanner_current_batch = batch_no;

    frm.set_value("batch_scanner_qty", data.qty || 0);
    frm.set_value("batch_scanner_warehouse", data.warehouse || '');

    frappe.show_alert({
        message: `تم مسح الباتش بنجاح<br>
                  الصنف: ${data.item_code}<br>
                  المخزن: ${data.warehouse || 'غير محدد'}<br>
                  الكمية: ${data.qty || 0}<br>
                  وحدة القياس: ${data.stock_uom}`,
        indicator: 'green'
    }, 5);

    if (!is_single_warehouse) {
        frm.fields_dict['batch_scanner_qty'].$input.focus();
        frm.fields_dict['batch_scanner_qty'].$input.select();
    }
}

function clear_scanner_data(frm) {
    frm.set_value("batch_scanner_input", "");
    frm.set_value("batch_scanner_qty", "");
    frm.set_value("batch_scanner_warehouse", "");
    frm.batch_scanner_item = null;
    frm.batch_scanner_current_batch = null;
}







// ===============================================================
// ===============================================================
// ===============================================================





// ========================================================================
// ========================================================================
// =======  START  Toggle Material Transfer Layout "Stock Entry"   ========






frappe.ui.form.on('Stock Entry', {
    refresh(frm) {
        frm.trigger("handle_material_transfer_mode");
    },

    update_stock_entry_type_to_material_transfer_a_001(frm) {
        frm.trigger("handle_material_transfer_mode");
    },

    handle_material_transfer_mode(frm) {
        const allowed_fields = [
            'company','posting_date','posting_time','set_posting_time','to_warehouse',
            'scan_barcode_section_material_transfer','batch_scanner_input','batch_scanner_qty',
            'batch_scanner_warehouse','btn_add_batch_item','items',
            'update_stock_entry_type_to_material_transfer_a_001'
        ];

        if (!frm.doc.update_stock_entry_type_to_material_transfer_a_001) {
            frm.fields.forEach(field => field.df.hidden = 0);
            frm.refresh_fields();
            return;
        }

        frm.set_value('stock_entry_type', 'Material Transfer');
        frm.fields.forEach(field => {
            field.df.hidden = !allowed_fields.includes(field.df.fieldname);
        });
        frm.fields.forEach(field => {
            if (field.df.fieldtype === "Section Break") field.df.hidden = 0;
        });

        frm.refresh_fields();

        const openSectionByText = (frm, text, opts={interval:200, maxAttempts:20}) => {
            const $wrap = (frm.wrapper) ? $(frm.wrapper) : (frm.$wrapper || $(document));
            let attempts = 0;
            const iv = setInterval(() => {
                attempts++;
                const $section = $wrap.find('.form-section').filter(function() {
                    const headText = $(this).find('.section-head').text().trim().replace(/\s+/g, ' ');
                    return headText.includes(text);
                }).first();

                if ($section.length) {
                    const $head = $section.find('.section-head.collapsible').first();

                    if ($head.length) {
                        if ($head.hasClass('collapsed')) {
                            $head.trigger('click');
                            console.log(`✅ Clicked section head to open: "${text}" (attempt ${attempts})`);
                        } else {
                            $section.find('.section-body').show();
                            console.log(`ℹ️ Section already open: "${text}"`);
                        }
                    } else {
                        $section.removeClass('collapsed');
                        $section.find('.section-body').show();
                        console.log(`ℹ️ Fallback opened section by class remove: "${text}"`);
                    }

                    clearInterval(iv);
                    return;
                }

                if (attempts >= opts.maxAttempts) {
                    clearInterval(iv);
                    console.warn(`❌ Could not find/open section "${text}" after ${attempts} attempts`);
                }
            }, opts.interval);
        };

        frappe.after_ajax(() => {
            openSectionByText(frm, "النماذج الافتراضية", {interval: 200, maxAttempts: 25});
        });
    }
});








// =======  END  Toggle Material Transfer Layout "Stock Entry"   ========
// ========================================================================
// ========================================================================







// ===============================================================
// ===============================================================
// ===============================================================





// ----------------------------------------------------------------
// ----------------------------------------------------------------


// ===============================================================
// ===============================================================
// ===============================================================



//
//// ========================================================================
//// ========================================================================
//// -----------------------------------------------------------------------
//// =======  START batch_scanner_input "Delivery Note"  ========
//
//
//
//
//
//frappe.ui.form.on('Delivery Note', {
//
//    onload_post_render: function(frm) {
//        reposition_batch_scanner_section_delivery_note(frm);
//
//        if (frm.fields_dict["batch_scanner_input_delivery_note"] && frm.fields_dict["batch_scanner_input_delivery_note"].$input) {
//            frm.fields_dict["batch_scanner_input_delivery_note"].$input.off('keydown.batch_enter');
//            frm.fields_dict["batch_scanner_input_delivery_note"].$input.on('keydown.batch_enter', function(e) {
//                if (e.which === 13) {
//                    e.preventDefault();
//                }
//            });
//        }
//    },
//
//
//
////    refresh: function(frm) {
////        reposition_batch_scanner_section_delivery_note(frm);
////
////        frm.trigger("handle_delivery_note_mode");
////
////        if (frm.fields_dict['batch_scanner_input_delivery_note'] && !frm.custom_buttons_attached) {
////
////
////            let $field_wrapper = frm.fields_dict['batch_scanner_input_delivery_note'].$wrapper;
////            $field_wrapper.css('position', 'relative');
////
////            let scan_btn_html = `
////                <a class="btn-open no-decoration" title="Scan" id="btn_scan_batch"
////                   style="position: absolute; left: 5px; top: 70%; transform: translateY(-50%); cursor: pointer;">
////                    <svg class="icon icon-sm" aria-hidden="true">
////                        <use href="#icon-scan"></use>
////                    </svg>
////                </a>`;
////
////            $field_wrapper.append(scan_btn_html);
////
////            $field_wrapper.find('#btn_scan_batch').on('click', function() {
////                frappe.show_alert({
////                    message: "جاهز لمسح الباركود",
////                    indicator: 'blue'
////                });
////                frm.fields_dict['batch_scanner_input_delivery_note'].$input.focus();
////            });
////
////            frm.fields_dict["batch_scanner_input_delivery_note"].$input.off('keydown').on('keydown', function(e) {
////                if (e.which === 13) {
////                    e.preventDefault();
////                }
////            });
////
////            frm.custom_buttons_attached = true;
////        }
////
////        setup_batch_input_enter_key_delivery_note(frm);
////    },
//
//
//
//    refresh: function(frm) {
//        reposition_batch_scanner_section_delivery_note(frm);
//
//        frm.trigger("handle_delivery_note_mode");
//
//        if (frm.fields_dict['batch_scanner_input_delivery_note']) {
//            let $field_wrapper = frm.fields_dict['batch_scanner_input_delivery_note'].$wrapper;
//            if ($field_wrapper && $field_wrapper.find('#btn_scan_batch').length === 0) {
//
//                $field_wrapper.css('position', 'relative');
//
//                let scan_btn_html = `
//                    <a class="btn-open no-decoration" title="Scan" id="btn_scan_batch"
//                       style="position: absolute; left: 5px; top: 70%; transform: translateY(-50%); cursor: pointer;">
//                        <svg class="icon icon-sm" aria-hidden="true">
//                            <use href="#icon-scan"></use>
//                        </svg>
//                    </a>`;
//
//                $field_wrapper.append(scan_btn_html);
//
//                $field_wrapper.find('#btn_scan_batch').on('click', function() {
//                    frappe.show_alert({
//                        message: "جاهز لمسح الباركود",
//                        indicator: 'blue'
//                    });
//                    if (frm.fields_dict['batch_scanner_input_delivery_note'] && frm.fields_dict['batch_scanner_input_delivery_note'].$input) {
//                        frm.fields_dict['batch_scanner_input_delivery_note'].$input.focus();
//                    }
//                });
//
//                if (frm.fields_dict["batch_scanner_input_delivery_note"] && frm.fields_dict["batch_scanner_input_delivery_note"].$input) {
//                    frm.fields_dict["batch_scanner_input_delivery_note"].$input.off('keydown').on('keydown', function(e) {
//                        if (e.which === 13) {
//                            e.preventDefault();
//                        }
//                    });
//                }
//            }
//        }
//
//        setup_batch_input_enter_key_delivery_note(frm);
//    },
//
//
//
//    on_submit: function(frm) {
//        frm.custom_buttons_attached = false;
//
//        setTimeout(() => frm.refresh(), 100);
//    },
//
//    on_cancel: function(frm) {
//        frm.custom_buttons_attached = false;
//        setTimeout(() => frm.refresh(), 100);
//    },
//
//
//
//    update_delivery_note_type_to_delivery_a_001(frm) {
//        frm.trigger("handle_delivery_note_mode");
//    },
//
//    batch_scanner_input_delivery_note: function(frm) {
//        if (!frm.doc.batch_scanner_input_delivery_note || frm.doc.batch_scanner_input_delivery_note.trim() === '') return;
//        if (frm.is_processing_batch) return;
//
//        frm.is_processing_batch = true;
//        let batch_no = frm.doc.batch_scanner_input_delivery_note.trim();
//
//        let warehouse_to_use = frm.doc.set_warehouse || frm.doc.batch_scanner_warehouse_delivery_note || null;
//
//        frappe.call({
//            method: "omsteel_test_001.omsteel_test_001.production_items_table.get_batch_item_details_type_dn",
//            args: {
//                batch_no: batch_no,
//                company: frm.doc.company,
//                delivery_note_name: frm.doc.__islocal ? null : frm.doc.name,
//                set_warehouse: warehouse_to_use
//            },
//            freeze: true,
//            freeze_message: __('جاري جلب بيانات الباتش...'),
//            callback: function(r) {
//                frm.is_processing_batch = false;
//
//                if (r.message) {
//                    let data = r.message;
//
//                    if (data.no_stock) {
//                        frappe.msgprint({
//                            title: __('تنبيه'),
//                            message: __('لا يوجد رصيد متاح للباتش {0}<br>الصنف: {1}', [batch_no, data.item_code]),
//                            indicator: 'orange'
//                        });
//                        frm.set_value("batch_scanner_input_delivery_note", "");
//                        return;
//                    }
//
//                    if (data.multiple_warehouses && data.warehouses) {
//                        show_warehouse_selection_dialog_delivery_note(frm, data, batch_no);
//                    } else if (data.single_warehouse) {
//                        set_batch_data_delivery_note(frm, data, batch_no, true);
//                    } else {
//                        set_batch_data_delivery_note(frm, data, batch_no, false);
//                    }
//                }
//            },
//            error: function(r) {
//                frm.is_processing_batch = false;
//                frappe.msgprint(__('فشل في جلب بيانات الباتش'));
//                frm.set_value("batch_scanner_input_delivery_note", "");
//            }
//        });
//    },
//
//    btn_add_batch_item_delivery_note: function(frm) {
//        if (!frm.batch_scanner_item) {
//            frappe.show_alert({ message: "من فضلك امسح باركود الباتش أولاً", indicator: 'red' });
//            return;
//        }
//
//        let qty = frm.doc.batch_scanner_qty_delivery_note;
//        if (!qty || qty <= 0) {
//            frappe.msgprint(__('من فضلك أدخل كمية صحيحة'));
//            return;
//        }
//
//        let target_warehouse = frm.doc.set_warehouse || frm.doc.batch_scanner_warehouse_delivery_note || (frm.batch_scanner_item && frm.batch_scanner_item.warehouse) || '';
//
//        if (!target_warehouse) {
//            frappe.msgprint(__('من فضلك حدد المخزن'));
//            return;
//        }
//
//        let stock_uom = (frm.batch_scanner_item && (frm.batch_scanner_item.stock_uom || frm.batch_scanner_item.uom)) || '';
//
//        let child = frm.add_child("items");
//
//        child.item_code = frm.batch_scanner_item.item_code;
//        child.item_name = frm.batch_scanner_item.item_name || '';
//        child.description = (frm.batch_scanner_item.item_name && !frm.batch_scanner_item.description) ? frm.batch_scanner_item.item_name : (frm.batch_scanner_item.description || '');
//        child.warehouse = target_warehouse;
//        child.qty = qty;
//        if (stock_uom) {
//            child.uom = stock_uom;
//            child.stock_uom = stock_uom;
//        }
//        child.use_serial_batch_fields = 1;
//        child.batch_no = frm.batch_scanner_current_batch || '';
//
//        frm.refresh_field("items");
//
//        clear_scanner_data_delivery_note(frm);
//
//        frappe.show_alert({ message: 'تم إضافة الصنف بنجاح', indicator: 'green' });
//    },
//
//    validate: function(frm) {
//        let cleaned_items = frm.doc.items.filter(row => row.item_code);
//
//        if (cleaned_items.length !== frm.doc.items.length) {
//            frm.clear_table("items");
//            cleaned_items.forEach(row => {
//                let child = frm.add_child("items");
//                Object.keys(row).forEach(key => {
//                    if (key !== 'name' && key !== '__islocal') {
//                        child[key] = row[key];
//                    }
//                });
//            });
//            frm.refresh_field("items");
//        }
//
//        let changed = false;
//        let missing_item_codes = [];
//        frm.doc.items.forEach(row => {
//            if ((!row.uom || row.uom === "") && (row.stock_uom && row.stock_uom !== "")) {
//                frappe.model.set_value(row.doctype, row.name, "uom", row.stock_uom);
//                changed = true;
//            }
//            if ((!row.item_name || row.item_name === "") && row.item_code) {
//                missing_item_codes.push({doctype: row.doctype, name: row.name, item_code: row.item_code});
//            }
//        });
//
//        if (missing_item_codes.length) {
//            missing_item_codes.forEach(r => {
//                frappe.db.get_value('Item', r.item_code, ['item_name','description'], function(resp) {
//                    if (resp && resp.message) {
//                        if (resp.message.item_name) {
//                            frappe.model.set_value(r.doctype, r.name, "item_name", resp.message.item_name);
//                        }
//                        if (resp.message.description) {
//                            frappe.model.set_value(r.doctype, r.name, "description", resp.message.description);
//                        }
//                    }
//                });
//            });
//            changed = true;
//        }
//
//        if (changed) {
//            frm.refresh_field("items");
//        }
//
//        clear_scanner_data_delivery_note(frm);
//    },
//
//    handle_delivery_note_mode(frm) {
//        const allowed_fields = [
//            'company', 'customer', 'posting_date', 'posting_time', 'set_posting_time',
//            'set_warehouse', 'scan_barcode_section_delivery_note',
//            'batch_scanner_input_delivery_note', 'batch_scanner_qty_delivery_note', 'batch_scanner_warehouse_delivery_note',
//            'batch_scanner_item', 'batch_scanner_current_batch',
//            'btn_add_batch_item_delivery_note', 'items', 'items_section',
//            'update_delivery_note_type_to_delivery_a_001', 'return_against', 'against_sales_order_to_delivery_a_001'
//        ];
//
//        if (!frm.doc.update_delivery_note_type_to_delivery_a_001) {
//            frm.fields.forEach(field => field.df.hidden = 0);
//            frm.refresh_fields();
//            return;
//        }
//
//        frm.fields.forEach(field => {
//            field.df.hidden = !allowed_fields.includes(field.df.fieldname);
//        });
//
//        frm.fields.forEach(field => {
//            if (field.df.fieldtype === "Section Break") {
//                field.df.hidden = 0;
//            }
//        });
//
//        setTimeout(() => {
//            const batch_fields = [
//                'scan_barcode_section_delivery_note',
//                'batch_scanner_input_delivery_note',
//                'batch_scanner_qty_delivery_note',
//                'batch_scanner_warehouse_delivery_note',
//                'batch_scanner_item',
//                'batch_scanner_current_batch',
//                'btn_add_batch_item_delivery_note'
//            ];
//
//            batch_fields.forEach(fieldname => {
//                if (frm.fields_dict[fieldname]) {
//                    frm.fields_dict[fieldname].df.hidden = 0;
//                    frm.fields_dict[fieldname].$wrapper.show();
//                }
//            });
//
//            if (frm.fields_dict['items_section']) {
//                frm.fields_dict['items_section'].df.hidden = 0;
//                frm.fields_dict['items_section'].$wrapper.show();
//            }
//
//            reposition_batch_scanner_section_delivery_note(frm);
//        }, 100);
//
//        frm.refresh_fields();
//
//        const openSectionByText = (frm, text, opts={interval:200, maxAttempts:20}) => {
//            const $wrap = (frm.wrapper) ? $(frm.wrapper) : (frm.$wrapper || $(document));
//            let attempts = 0;
//            const iv = setInterval(() => {
//                attempts++;
//                const $section = $wrap.find('.form-section').filter(function() {
//                    const headText = $(this).find('.section-head').text().trim().replace(/\s+/g, ' ');
//                    return headText.includes(text);
//                }).first();
//
//                if ($section.length) {
//                    const $head = $section.find('.section-head.collapsible').first();
//                    if ($head.length) {
//                        if ($head.hasClass('collapsed')) {
//                            $head.trigger('click');
//                        } else {
//                            $section.find('.section-body').show();
//                        }
//                    } else {
//                        $section.removeClass('collapsed');
//                        $section.find('.section-body').show();
//                    }
//                    clearInterval(iv);
//                    return;
//                }
//
//                if (attempts >= opts.maxAttempts) {
//                    clearInterval(iv);
//                }
//            }, opts.interval);
//        };
//
//        frappe.after_ajax(() => {
//            openSectionByText(frm, "النماذج الافتراضية", {interval: 200, maxAttempts: 25});
//        });
//    }
//});
//
//frappe.ui.form.on('Delivery Note Item', {
//    item_code: function(frm, cdt, cdn) {
//        let row = locals[cdt][cdn];
//
//        if (row.item_code) {
//            setTimeout(() => {
//                if (row.stock_uom && !row.uom) {
//                    frappe.model.set_value(cdt, cdn, "uom", row.stock_uom);
//                }
//                if (!row.item_name) {
//                    frappe.db.get_value('Item', row.item_code, ['item_name','description'], function(r) {
//                        if (r && r.message) {
//                            if (r.message.item_name) {
//                                frappe.model.set_value(cdt, cdn, "item_name", r.message.item_name);
//                            }
//                            if (r.message.description) {
//                                frappe.model.set_value(cdt, cdn, "description", r.message.description);
//                            }
//                        }
//                    });
//                }
//            }, 300);
//        }
//    },
//
//    items_add: function(frm, cdt, cdn) {
//        let row = locals[cdt][cdn];
//        if (row.item_code) {
//            if (row.stock_uom && !row.uom) {
//                frappe.model.set_value(cdt, cdn, "uom", row.stock_uom);
//            }
//            if (!row.item_name) {
//                frappe.db.get_value('Item', row.item_code, ['item_name','description'], function(r) {
//                    if (r && r.message) {
//                        if (r.message.item_name) {
//                            frappe.model.set_value(cdt, cdn, "item_name", r.message.item_name);
//                        }
//                        if (r.message.description) {
//                            frappe.model.set_value(cdt, cdn, "description", r.message.description);
//                        }
//                    }
//                });
//            }
//        }
//    }
//});
//
//function reposition_batch_scanner_section_delivery_note(frm) {
//    setTimeout(() => {
//        const items_wrapper = frm.fields_dict['items'] && frm.fields_dict['items'].$wrapper;
//
//        const batch_section_name = 'scan_barcode_section_delivery_note';
//        const batch_scanner_wrapper = frm.fields_dict[batch_section_name] && frm.fields_dict[batch_section_name].$wrapper;
//
//        if (items_wrapper && batch_scanner_wrapper) {
//            const items_section = items_wrapper.closest('.form-section');
//            const batch_section = batch_scanner_wrapper.closest('.form-section');
//
//            if (items_section.length && batch_section.length) {
//                batch_section.show();
//                batch_section.removeClass('hide-control');
//
//                batch_section.insertAfter(items_section);
//
//                const $head = batch_section.find('.section-head.collapsible').first();
//                if ($head.length && $head.hasClass('collapsed')) {
//                    $head.trigger('click');
//                } else {
//                    batch_section.find('.section-body').show();
//                }
//            }
//        }
//    }, 500);
//}
//
//function setup_batch_input_enter_key_delivery_note(frm) {
//    if (frm.fields_dict['batch_scanner_input_delivery_note'] && frm.fields_dict['batch_scanner_input_delivery_note'].$input) {
//        frm.fields_dict['batch_scanner_input_delivery_note'].$input.off('keypress.batch_enter');
//        frm.fields_dict['batch_scanner_input_delivery_note'].$input.on('keypress.batch_enter', function(e) {
//            if (e.which === 13 && frm.batch_scanner_item && frm.doc.batch_scanner_warehouse_delivery_note) {
//                e.preventDefault();
//                frm.trigger('btn_add_batch_item_delivery_note');
//            }
//        });
//    }
//}
//
//function show_warehouse_selection_dialog_delivery_note(frm, data, batch_no) {
//    if (frm._batch_dialog_open) return;
//    frm._batch_dialog_open = true;
//
//    let dialog = new frappe.ui.Dialog({
//        title: __('اختر المخزن'),
//        fields: [
//            {
//                fieldname: 'warehouse_info',
//                fieldtype: 'HTML',
//                options: `<div style="margin-bottom: 15px; padding: 10px; background-color: #f8f9fa; border-radius: 5px;">
//                    <strong>الصنف:</strong> ${data.item_code}<br>
//                    <strong>اسم الصنف:</strong> ${data.item_name || ''}<br>
//                    <strong>الباتش:</strong> ${batch_no}<br>
//                    <strong>وحدة القياس:</strong> ${data.stock_uom}
//                </div>`
//            },
//            {
//                fieldname: 'warehouse',
//                label: __('المخزن'),
//                fieldtype: 'Select',
//                options: data.warehouses.map(w => w.warehouse),
//                reqd: 1,
//                onchange: function() {
//                    let selected_wh = dialog.get_value('warehouse');
//                    let wh_data = data.warehouses.find(w => w.warehouse === selected_wh);
//                    if (wh_data) {
//                        dialog.set_value('available_qty', wh_data.qty);
//                        dialog.set_value('qty', wh_data.qty);
//                    }
//                }
//            },
//            {
//                fieldname: 'available_qty',
//                label: __('الكمية المتاحة'),
//                fieldtype: 'Float',
//                read_only: 1
//            },
//            {
//                fieldname: 'qty',
//                label: __('الكمية المطلوبة'),
//                fieldtype: 'Float',
//                reqd: 1
//            }
//        ],
//        primary_action_label: __('تأكيد'),
//        primary_action: function(values) {
//            let selected_wh = data.warehouses.find(w => w.warehouse === values.warehouse);
//
//            if (values.qty > selected_wh.qty) {
//                frappe.msgprint(__('الكمية المطلوبة أكبر من الكمية المتاحة'));
//                return;
//            }
//
//            let batch_data = {
//                item_code: data.item_code,
//                item_name: data.item_name,
//                warehouse: selected_wh.warehouse,
//                qty: values.qty,
//                stock_uom: data.stock_uom,
//                uom: data.stock_uom
//            };
//
//            set_batch_data_delivery_note(frm, batch_data, batch_no, false);
//            dialog.hide();
//        }
//    });
//
//    dialog.onhide = function() {
//        frm._batch_dialog_open = false;
//    };
//
//    dialog.set_value('warehouse', data.warehouses[0].warehouse);
//    dialog.set_value('available_qty', data.warehouses[0].qty);
//    dialog.set_value('qty', data.warehouses[0].qty);
//
//    dialog.show();
//}
//
//function set_batch_data_delivery_note(frm, data, batch_no, is_single_warehouse) {
//    frm.batch_scanner_item = data;
//    frm.batch_scanner_current_batch = batch_no;
//
//    if (frm.fields_dict['batch_scanner_qty_delivery_note']) {
//        frm.set_value("batch_scanner_qty_delivery_note", data.qty || 0);
//    }
//
//    let warehouse_value = data.warehouse || frm.doc.set_warehouse || frm.doc.batch_scanner_warehouse_delivery_note || '';
//
//    if (frm.fields_dict['batch_scanner_warehouse_delivery_note']) {
//        frm.set_value("batch_scanner_warehouse_delivery_note", warehouse_value);
//    }
//    if (frm.fields_dict['batch_scanner_item']) {
//        frm.set_value("batch_scanner_item", data.item_code || '');
//    }
//    if (frm.fields_dict['batch_scanner_current_batch']) {
//        frm.set_value("batch_scanner_current_batch", batch_no || '');
//    }
//
//    frappe.show_alert({
//        message: `تم مسح الباتش بنجاح<br>
//                  الصنف: ${data.item_code}<br>
//                  المخزن: ${warehouse_value || 'غير محدد'}<br>
//                  الكمية: ${data.qty || 0}<br>
//                  وحدة القياس: ${data.stock_uom}`,
//        indicator: 'green'
//    }, 5);
//
//    if (!is_single_warehouse && frm.fields_dict['batch_scanner_qty_delivery_note']) {
//        frm.fields_dict['batch_scanner_qty_delivery_note'].$input.focus();
//        frm.fields_dict['batch_scanner_qty_delivery_note'].$input.select();
//    }
//}
//
//function clear_scanner_data_delivery_note(frm) {
//    if (frm.fields_dict['batch_scanner_input_delivery_note']) {
//        frm.set_value("batch_scanner_input_delivery_note", "");
//    }
//    if (frm.fields_dict['batch_scanner_qty_delivery_note']) {
//        frm.set_value("batch_scanner_qty_delivery_note", "");
//    }
//    if (frm.fields_dict['batch_scanner_warehouse_delivery_note']) {
//        frm.set_value("batch_scanner_warehouse_delivery_note", "");
//    }
//    if (frm.fields_dict['batch_scanner_item']) {
//        frm.set_value("batch_scanner_item", "");
//    }
//    if (frm.fields_dict['batch_scanner_current_batch']) {
//        frm.set_value("batch_scanner_current_batch", "");
//    }
//    frm.batch_scanner_item = null;
//    frm.batch_scanner_current_batch = null;
//}
//
//
//
//
//
//
//
//// =======  END batch_scanner_input "Delivery Note"  ========
//// -----------------------------------------------------------------------
//// ========================================================================
//// ========================================================================





// ========================================================================
// ========================================================================
// -----------------------------------------------------------------------
//// =======  START batch_scanner_input "Delivery Note" V_2 ========





// ----------- ====== ---------------




// =======================================================
// Helper: normalize text for comparison
// =======================================================
function normalizeText(text) {
    return (text || '').trim().replace(/\s+/g, ' ');
}



// =======================================================
// Check User setting from Python
// =======================================================

function check_user_scanner_mode_dn(frm) {

    frappe.call({

        method:
            "omsteel_test_001.omsteel_test_001.production_items_table.get_delivery_note_scanner_mode",

        freeze: false,

        callback: function(r) {

            if (!r.message) return;

            let user_enabled =
                r.message.user_enabled ? true : false;

            let current_val =
                frm.doc.update_delivery_note_type_to_delivery_a_001
                ? true : false;


            if (user_enabled) {

                if (!current_val) {
//                if (current_val) {
                    frm.set_value(
                        'update_delivery_note_type_to_delivery_a_001',
                        1
                    );
                }

                frm.set_df_property(
                    'update_delivery_note_type_to_delivery_a_001',
                    'read_only',
                    1
                );

                frm.refresh_field(
                    'update_delivery_note_type_to_delivery_a_001'
                );

                apply_delivery_note_mode(frm, true);

                setTimeout(function() {
                    attach_so_menu_hook_dn(frm);
                }, 800);

            } else {

                frm.set_df_property(
                    'update_delivery_note_type_to_delivery_a_001',
                    'read_only',
                    0
                );

                frm.refresh_field(
                    'update_delivery_note_type_to_delivery_a_001'
                );

                apply_delivery_note_mode(frm, current_val);

                if (current_val) {
                    setTimeout(function() {
                        attach_so_menu_hook_dn(frm);
                    }, 800);
                }
            }
        }
    });
}





// =======================================================
// Apply show/hide logic based on checkbox value
// =======================================================
function apply_delivery_note_mode(frm, is_active) {

    if (!is_active) {
        // ── FALSE → show ALL fields, restore everything ──
        frm.fields.forEach(function(field) {
            field.df.hidden = 0;
        });

        frm.refresh_fields();

        setTimeout(function() {
            frm.fields.forEach(function(field) {
                let fd = frm.fields_dict[field.df.fieldname];
                if (fd && fd.$wrapper) {
                    fd.$wrapper.show();
                }
            });

            $('.form-section').show();
            $('.form-section .section-body').show();

            let items_fd = frm.fields_dict['items'];
            if (items_fd && items_fd.grid) {
                let g = items_fd.grid;
                g.df.read_only          = 0;
                g.df.cannot_add_rows    = 0;
                g.df.cannot_delete_rows = 0;
                g.refresh();
            }

            frm.refresh_field('items');



            // -------------- V_2 --------------------
            // ── RESTORE Add Row buttons ──
            set_items_add_row_buttons_visibility(frm, false);


        }, 100);

        return;
    }

    // ── TRUE → hide everything except allowed_fields ──
    const allowed_fields = [
        'company', 'customer', 'posting_date', 'posting_time',
        'set_posting_time', 'set_warehouse',
        'scan_barcode_section_delivery_note',
        'batch_scanner_input_delivery_note',
        'batch_scanner_qty_delivery_note',
        'batch_scanner_warehouse_delivery_note',
        'batch_scanner_item', 'batch_scanner_current_batch',
        'btn_add_batch_item_delivery_note', 'items', 'items_section',
        'update_delivery_note_type_to_delivery_a_001', 'return_against',
        'against_sales_order_to_delivery_a_001',
        'check_validate_against_sales_order_to_delivery_a_001',
        // --
        'branch_link_mode_of_payment_dn_a_001',
        'branch_link_app_additional_settings_to_config',
        'data_set_warehouse_form_app_additional_settings_to_config'

    ];

    frm.fields.forEach(function(field) {
        if (field.df.fieldtype === 'Section Break' ||
            field.df.fieldtype === 'Column Break') {
            field.df.hidden = 0;
        } else {
            field.df.hidden =
                allowed_fields.includes(field.df.fieldname) ? 0 : 1;
        }
    });

    frm.refresh_fields();

    setTimeout(function() {
        const must_show = [
            'scan_barcode_section_delivery_note',
            'batch_scanner_input_delivery_note',
            'batch_scanner_qty_delivery_note',
            'batch_scanner_warehouse_delivery_note',
            'batch_scanner_item',
            'batch_scanner_current_batch',
            'btn_add_batch_item_delivery_note',
            'items_section',
            'check_validate_against_sales_order_to_delivery_a_001',
            'against_sales_order_to_delivery_a_001',
            'update_delivery_note_type_to_delivery_a_001',
            'items'
        ];

        must_show.forEach(function(fieldname) {
            let fd = frm.fields_dict[fieldname];
            if (fd) {
                fd.df.hidden = 0;
                if (fd.$wrapper) fd.$wrapper.show();
            }
        });

        let items_fd = frm.fields_dict['items'];
        if (items_fd && items_fd.$wrapper) {
            items_fd.$wrapper.show();
            items_fd.$wrapper
                .closest('.form-section')
                .show()
                .find('.section-body')
                .show();
        }

        frm.refresh_field('items');
        make_check_so_table_readonly_dn(frm);



        // -------------- V_2 --------------------
        // ── HIDE Add Row buttons ──
        set_items_add_row_buttons_visibility(frm, true);


        reposition_batch_scanner_section_delivery_note(frm);
        open_so_section_by_fieldname(
            frm,
            'against_sales_order_to_delivery_a_001',
            { interval: 200, maxAttempts: 25 }
        );
    }, 150);
}


// =======================================================
// Open collapsed section by fieldname
// =======================================================
function open_so_section_by_fieldname(frm, fieldname, opts) {
    opts = opts || { interval: 200, maxAttempts: 20 };
    if (!frm.fields_dict[fieldname]) return;

    let attempts = 0;
    const iv = setInterval(function() {
        attempts++;

        let fd = frm.fields_dict[fieldname];
        if (fd && fd.$wrapper && fd.$wrapper.length) {
            let $section = fd.$wrapper.closest('.form-section');
            if ($section.length) {
                let $head =
                    $section.find('.section-head.collapsible').first();

                if ($head.length) {
                    if ($head.hasClass('collapsed')) {
                        $head.trigger('click');
                    } else {
                        $section.find('.section-body').show();
                    }
                } else {
                    $section.removeClass('collapsed');
                    $section.find('.section-body').show();
                }

                clearInterval(iv);
                return;
            }
        }

        if (attempts >= opts.maxAttempts) clearInterval(iv);

    }, opts.interval);
}


// =======================================================
// Main Form Events
// =======================================================
frappe.ui.form.on('Delivery Note', {

    onload_post_render: function(frm) {
        reposition_batch_scanner_section_delivery_note(frm);

        let fd = frm.fields_dict["batch_scanner_input_delivery_note"];
        if (fd && fd.$input) {
            fd.$input
                .off('keydown.batch_enter')
                .on('keydown.batch_enter', function(e) {
                    if (e.which === 13) e.preventDefault();
                });
        }
    },

    refresh: function(frm) {
        reposition_batch_scanner_section_delivery_note(frm);

        // Only apply mode when checkbox is TRUE
        let is_active =
            frm.doc.update_delivery_note_type_to_delivery_a_001
            ? true : false;

        if (is_active) {
            apply_delivery_note_mode(frm, true);
        }


        check_user_scanner_mode_dn(frm);

        // Scan button setup
        let fd_scan =
            frm.fields_dict['batch_scanner_input_delivery_note'];
        if (fd_scan) {
            let $fw = fd_scan.$wrapper;
            if ($fw && $fw.find('#btn_scan_batch').length === 0) {
                $fw.css('position', 'relative');
                $fw.append(`
                    <a class="btn-open no-decoration"
                       title="${__('Scan')}"
                       id="btn_scan_batch"
                       style="position:absolute;left:5px;top:70%;
                              transform:translateY(-50%);
                              cursor:pointer;">
                        <svg class="icon icon-sm" aria-hidden="true">
                            <use href="#icon-scan"></use>
                        </svg>
                    </a>`);

                $fw.find('#btn_scan_batch').on('click', function() {
                    frappe.show_alert({
                        message  : __('Ready to scan barcode'),
                        indicator: 'blue'
                    });
                    if (fd_scan.$input) fd_scan.$input.focus();
                });

                if (fd_scan.$input) {
                    fd_scan.$input
                        .off('keydown')
                        .on('keydown', function(e) {
                            if (e.which === 13) e.preventDefault();
                        });
                }
            }
        }

        setup_batch_input_enter_key_delivery_note(frm);

        // ── KEY FIX: only attach SO hook when checkbox is ON ──
        if (is_active) {
            setTimeout(function() {
                attach_so_menu_hook_dn(frm);
            }, 800);
        }

        make_check_so_table_readonly_dn(frm);
    },

    on_submit: function(frm) {
        frm.custom_buttons_attached = false;
        setTimeout(function() { frm.refresh(); }, 100);
    },

    on_cancel: function(frm) {
        frm.custom_buttons_attached = false;
        setTimeout(function() { frm.refresh(); }, 100);
    },

    // =======================================================
    // Checkbox changed
    // =======================================================
    update_delivery_note_type_to_delivery_a_001: function(frm) {
        let is_active =
            frm.doc.update_delivery_note_type_to_delivery_a_001
            ? true : false;

        console.log(
            "[DN Mode] Checkbox toggled → is_active =", is_active
        );

        apply_delivery_note_mode(frm, is_active);

        // Attach SO hook only when turned ON
        if (is_active) {
            setTimeout(function() {
                attach_so_menu_hook_dn(frm);
            }, 800);
        } else {
            // Detach SO hook when turned OFF
            $('[data-label]').each(function() {
                let raw =
                    decodeURIComponent(
                        $(this).attr('data-label') || '');
                if (raw.includes('Sales Order') ||
                    raw.includes('طلب المبيعات')) {
                    $(this).off('click.dn_so_hook');
                }
            });
        }

        // Validate items against SO if active + SO + items exist
        if (
            is_active &&
            frm.doc.against_sales_order_to_delivery_a_001 &&
            frm.doc.against_sales_order_to_delivery_a_001 !== '0' &&
            frm.doc.against_sales_order_to_delivery_a_001.trim() !== '' &&
            frm.doc.items &&
            frm.doc.items.length > 0
        ) {
            validate_items_against_so_dn(
                frm,
                frm.doc.against_sales_order_to_delivery_a_001
            );
        }
    },

    batch_scanner_input_delivery_note: function(frm) {
        if (!frm.doc.batch_scanner_input_delivery_note ||
            frm.doc.batch_scanner_input_delivery_note.trim() === '') {
            return;
        }
        if (frm.is_processing_batch) return;

        frm.is_processing_batch = true;
        let batch_no =
            frm.doc.batch_scanner_input_delivery_note.trim();
        let warehouse_to_use =
            frm.doc.set_warehouse ||
            frm.doc.batch_scanner_warehouse_delivery_note || null;

        frappe.call({
            method: "omsteel_test_001.omsteel_test_001"
                  + ".production_items_table"
                  + ".get_batch_item_details_type_dn",
            args: {
                batch_no          : batch_no,
                company           : frm.doc.company,
                delivery_note_name: frm.doc.name || null,
                set_warehouse     : warehouse_to_use
            },
            freeze        : true,
            freeze_message: __('Fetching batch data...'),
            callback: function(r) {
                frm.is_processing_batch = false;
                if (!r.message) return;

                let data = r.message;

                if (data.no_stock) {
                    frappe.msgprint({
                        title    : __('Warning'),
                        message  : __(
                            'No available stock for batch {0},'
                          + ' Item: {1}',
                            [batch_no, data.item_code]
                        ),
                        indicator: 'orange'
                    });
                    frm.set_value(
                        "batch_scanner_input_delivery_note", "");
                    return;
                }

                if (data.multiple_warehouses && data.warehouses) {
                    show_warehouse_selection_dialog_delivery_note(
                        frm, data, batch_no);
                } else if (data.single_warehouse) {
                    set_batch_data_delivery_note(
                        frm, data, batch_no, true);
                } else {
                    set_batch_data_delivery_note(
                        frm, data, batch_no, false);
                }
            },
            error: function() {
                frm.is_processing_batch = false;
                frappe.msgprint(__('Failed to fetch batch data'));
                frm.set_value(
                    "batch_scanner_input_delivery_note", "");
            }
        });
    },

    btn_add_batch_item_delivery_note: function(frm) {
        if (!frm.batch_scanner_item) {
            frappe.show_alert({
                message  : __('Please scan a batch barcode first'),
                indicator: 'red'
            });
            return;
        }

        let qty = frm.doc.batch_scanner_qty_delivery_note;
        if (!qty || qty <= 0) {
            frappe.msgprint(__('Please enter a valid quantity'));
            return;
        }

        let target_warehouse =
            frm.doc.set_warehouse ||
            frm.doc.batch_scanner_warehouse_delivery_note ||
            (frm.batch_scanner_item &&
             frm.batch_scanner_item.warehouse) || '';

        if (!target_warehouse) {
            frappe.msgprint(__('Please select a warehouse'));
            return;
        }

        let stock_uom =
            (frm.batch_scanner_item &&
            (frm.batch_scanner_item.stock_uom ||
             frm.batch_scanner_item.uom)) || '';
        let so_from_header =
            frm.doc.against_sales_order_to_delivery_a_001 || '';
        let item_code = frm.batch_scanner_item.item_code;
        let batch_no  = frm.batch_scanner_current_batch || '';

        if (so_from_header) {
            frappe.call({
                method: "omsteel_test_001.omsteel_test_001"
                      + ".production_items_table"
                      + ".get_so_item_detail_for_dn",
                args: {
                    sales_order       : so_from_header,
                    item_code         : item_code,
                    delivery_note_name: frm.doc.name || ''
                },
                callback: function(r) {
                    let so_info =
                        (r && r.message) ? r.message : {};
                    let remaining =
                        so_info.remaining_qty !== undefined
                        ? so_info.remaining_qty : null;

                    if (remaining !== null && qty > remaining) {
                        frappe.show_alert({
                            message  : __(
                                'Warning: Qty {0} exceeds remaining'
                              + ' SO qty {1} for item {2}',
                                [qty, remaining, item_code]
                            ),
                            indicator: 'orange'
                        }, 6);
                    }

                    add_child_row_dn(
                        frm, item_code, qty, target_warehouse,
                        stock_uom, batch_no, so_from_header,
                        so_info.so_detail       || '',
                        so_info.rate            || 0,
                        so_info.price_list_rate || 0
                    );
                },
                error: function() {
                    add_child_row_dn(
                        frm, item_code, qty, target_warehouse,
                        stock_uom, batch_no, '', '', 0, 0);
                }
            });
        } else {
            add_child_row_dn(
                frm, item_code, qty, target_warehouse,
                stock_uom, batch_no, '', '', 0, 0);
        }
    },

    validate: function(frm) {
        let cleaned_items =
            frm.doc.items.filter(function(row) {
                return row.item_code;
            });

        if (cleaned_items.length !== frm.doc.items.length) {
            frm.clear_table("items");
            cleaned_items.forEach(function(row) {
                let child = frm.add_child("items");
                Object.keys(row).forEach(function(key) {
                    if (key !== 'name' && key !== '__islocal') {
                        child[key] = row[key];
                    }
                });
            });
            frm.refresh_field("items");
        }

        let changed            = false;
        let missing_item_codes = [];

        frm.doc.items.forEach(function(row) {
            if ((!row.uom || row.uom === "") &&
                (row.stock_uom && row.stock_uom !== "")) {
                frappe.model.set_value(
                    row.doctype, row.name, "uom", row.stock_uom);
                changed = true;
            }
            if ((!row.item_name || row.item_name === "") &&
                row.item_code) {
                missing_item_codes.push({
                    doctype  : row.doctype,
                    name     : row.name,
                    item_code: row.item_code
                });
            }
        });

        if (missing_item_codes.length) {
            missing_item_codes.forEach(function(r) {
                frappe.db.get_value(
                    'Item', r.item_code,
                    ['item_name', 'description'],
                    function(resp) {
                        if (resp && resp.message) {
                            if (resp.message.item_name) {
                                frappe.model.set_value(
                                    r.doctype, r.name,
                                    "item_name",
                                    resp.message.item_name);
                            }
                            if (resp.message.description) {
                                frappe.model.set_value(
                                    r.doctype, r.name,
                                    "description",
                                    resp.message.description);
                            }
                        }
                    }
                );
            });
            changed = true;
        }

        if (changed) frm.refresh_field("items");

        clear_scanner_data_delivery_note(frm);
    }
});


// =======================================================
// Delivery Note Item events
// =======================================================
frappe.ui.form.on('Delivery Note Item', {
    item_code: function(frm, cdt, cdn) {
        let row = locals[cdt][cdn];
        if (!row.item_code) return;

        setTimeout(function() {
            if (row.stock_uom && !row.uom) {
                frappe.model.set_value(
                    cdt, cdn, "uom", row.stock_uom);
            }
            if (!row.item_name) {
                frappe.db.get_value(
                    'Item', row.item_code,
                    ['item_name', 'description'],
                    function(r) {
                        if (!r || !r.message) return;
                        if (r.message.item_name) {
                            frappe.model.set_value(
                                cdt, cdn, "item_name",
                                r.message.item_name);
                        }
                        if (r.message.description) {
                            frappe.model.set_value(
                                cdt, cdn, "description",
                                r.message.description);
                        }
                    }
                );
            }
        }, 300);
    },

    items_add: function(frm, cdt, cdn) {
        let row = locals[cdt][cdn];
        if (!row.item_code) return;

        if (row.stock_uom && !row.uom) {
            frappe.model.set_value(cdt, cdn, "uom", row.stock_uom);
        }
        if (!row.item_name) {
            frappe.db.get_value(
                'Item', row.item_code,
                ['item_name', 'description'],
                function(r) {
                    if (!r || !r.message) return;
                    if (r.message.item_name) {
                        frappe.model.set_value(
                            cdt, cdn, "item_name",
                            r.message.item_name);
                    }
                    if (r.message.description) {
                        frappe.model.set_value(
                            cdt, cdn, "description",
                            r.message.description);
                    }
                }
            );
        }
    }
});


// =======================================================
// Add child row to items table
// =======================================================
function add_child_row_dn(frm, item_code, qty, warehouse,
                           stock_uom, batch_no,
                           against_sales_order, so_detail,
                           rate, price_list_rate) {
    let child = frm.add_child("items");

    child.item_code   = item_code;
    child.item_name   =
        (frm.batch_scanner_item &&
         frm.batch_scanner_item.item_name) || '';
    child.description =
        (frm.batch_scanner_item &&
         frm.batch_scanner_item.item_name &&
         !frm.batch_scanner_item.description)
        ? frm.batch_scanner_item.item_name
        : ((frm.batch_scanner_item &&
            frm.batch_scanner_item.description) || '');
    child.warehouse = warehouse;
    child.qty       = qty;

    if (stock_uom) {
        child.uom       = stock_uom;
        child.stock_uom = stock_uom;
    }

    child.use_serial_batch_fields = 1;
    child.batch_no                = batch_no;

    if (against_sales_order) {
        child.against_sales_order = against_sales_order;
    }
    if (so_detail)           child.so_detail       = so_detail;
    if (rate > 0)            child.rate            = rate;
    if (price_list_rate > 0) child.price_list_rate = price_list_rate;

    frm.refresh_field("items");
    clear_scanner_data_delivery_note(frm);
    frappe.show_alert({
        message  : __('Item added successfully'),
        indicator: 'green'
    });
}


// =======================================================
// Make SO check table read-only
// =======================================================
function make_check_so_table_readonly_dn(frm) {
    let fn =
        'check_validate_against_sales_order_to_delivery_a_001';
    if (!frm.fields_dict[fn]) return;

    let grid = frm.fields_dict[fn].grid;
    if (!grid) return;

    grid.add_new_row = function() { return; };

    frm.fields_dict[fn].df.read_only          = 1;
    frm.fields_dict[fn].df.cannot_add_rows    = 1;
    frm.fields_dict[fn].df.cannot_delete_rows = 1;

    if (grid.df) {
        grid.df.read_only          = 1;
        grid.df.cannot_add_rows    = 1;
        grid.df.cannot_delete_rows = 1;
    }

    let $w = frm.fields_dict[fn].$wrapper;
    if ($w) {
        $w.find(
            '.grid-add-row,.btn-open-row,.row-index,.grid-delete-row'
        ).hide();
        $w.off('click.readonly_dn', '.grid-row');
        $w.on('click.readonly_dn', '.grid-row', function(e) {
            e.stopImmediatePropagation();
            e.preventDefault();
            return false;
        });
    }

    grid.refresh();

    setTimeout(function() {
        if ($w) {
            $w.find('.grid-add-row').hide();
            $w.find('.btn-open-row').hide();
            $w.find('.grid-delete-row').hide();
            $w.find('.grid-body').css({
                'pointer-events': 'none',
                'user-select'   : 'none'
            });
        }
    }, 200);
}


// =======================================================
// Populate SO check table
// =======================================================
function populate_so_check_table_dn(frm, so_data) {
    let fn =
        'check_validate_against_sales_order_to_delivery_a_001';
    if (!frm.fields_dict[fn]) return;
    if (!so_data || !so_data.items || !so_data.items.length) return;

    frm.clear_table(fn);

    so_data.items.forEach(function(item) {
        let row = frm.add_child(fn);
        row.item_code_check_a_001           = item.item_code     || '';
        row.item_name__check_a_001          = item.item_name     || '';
        row.quantity_so_check_a_001         = item.so_qty        || 0;
        row.rate_so_check_a_001             = item.rate          || 0;
        row.quantity_so_against_check_a_001 = item.delivered_qty || 0;
        row.quantity_so_diff_check_a_001    = item.remaining_qty || 0;
    });

    frm.refresh_field(fn);

    setTimeout(function() {
        make_check_so_table_readonly_dn(frm);
    }, 300);
}


// =======================================================
// Attach SO menu hook
// ── ONLY called when checkbox is ON ──
// =======================================================
function attach_so_menu_hook_dn(frm) {
    let $btn = $();

    $('[data-label]').each(function() {
        let raw =
            decodeURIComponent($(this).attr('data-label') || '');
        if (raw === 'طلب المبيعات'       ||
            raw === 'Sales Order'         ||
            raw === __('Sales Order')     ||
            raw.includes('طلب المبيعات') ||
            raw.includes('Sales Order')) {
            $btn = $btn.add($(this));
        }
    });

    $btn.off('click.dn_so_hook');
    $btn.on('click.dn_so_hook', function() {
        // ── GUARD: only act if checkbox is still ON ──
        if (!frm.doc.update_delivery_note_type_to_delivery_a_001) {
            return;
        }
        frm._waiting_for_so_dialog = true;
        frm._items_count_before_so =
            frm.doc.items ? frm.doc.items.length : 0;
        wait_and_hook_so_dialog_dn(frm);
    });
}


// =======================================================
// Poll until SO dialog appears
// =======================================================
function wait_and_hook_so_dialog_dn(frm) {
    let attempts = 0;
    let max      = 50;

    let iv = setInterval(function() {
        attempts++;
        let $found = null;

        if (frappe.ui.open_dialogs &&
            frappe.ui.open_dialogs.length) {
            frappe.ui.open_dialogs.forEach(function(d) {
                if (d && d.$wrapper) {
                    if (d.$wrapper.find(
                        '.btn-modal-primary,.btn-primary').length) {
                        $found = d.$wrapper;
                        frm._so_dialog_instance = d;
                    }
                }
            });
        }

        if (!$found) {
            $('.modal:visible').each(function() {
                if ($(this).find(
                    '.btn-modal-primary,.btn-primary').length) {
                    $found = $(this);
                }
            });
        }

        if ($found && $found.length) {
            clearInterval(iv);
            hook_get_items_btn_dn(frm, $found);
        }

        if (attempts >= max) {
            clearInterval(iv);
            frm._waiting_for_so_dialog = false;
        }
    }, 100);
}


// =======================================================
// Hook Get Items button in SO dialog
// =======================================================
function hook_get_items_btn_dn(frm, $modal_wrapper) {
    let known_labels = [
        'Get Items', 'احصل على البنود', __('Get Items')
    ];

    let $btn = $modal_wrapper.find(
        '.btn-modal-primary,.btn-primary,button'
    ).filter(function() {
        let txt = normalizeText($(this).text());
        return known_labels.some(function(l) {
            return normalizeText(l) === txt;
        });
    });

    if (!$btn.length) {
        $btn = $modal_wrapper.find('.btn-modal-primary').last();
    }
    if (!$btn.length) {
        $btn = $modal_wrapper.find('.btn-primary').last();
    }
    if (!$btn.length) return;

    $btn.off('click.dn_get_items').on('click.dn_get_items',
        function() {
            // Guard: only act if checkbox is ON
            if (!frm.doc.update_delivery_note_type_to_delivery_a_001) {
                return;
            }
            let count_before =
                frm.doc.items ? frm.doc.items.length : 0;
            poll_for_new_items_dn(frm, count_before);
        }
    );
}


// =======================================================
// Poll until ERPNext adds rows from SO
// =======================================================
function poll_for_new_items_dn(frm, count_before) {
    let attempts = 0;
    let max      = 30;

    let iv = setInterval(function() {
        attempts++;
        let current_items = frm.doc.items || [];
        let count_now     = current_items.length;

        if (count_now > count_before) {
            clearInterval(iv);

            let so_name = null;
            for (let i = count_before;
                     i < current_items.length; i++) {
                let row = current_items[i];
                so_name =
                    row.against_sales_order ||
                    row.sales_order || null;
                if (so_name) break;
            }

            if (!so_name && frm._so_dialog_instance) {
                try {
                    so_name = frm._so_dialog_instance
                        .get_value('sales_order') || null;
                } catch(e) { /* ignore */ }
            }

            if (so_name) {
                setTimeout(function() {
                    process_so_selected_dn(frm, so_name);
                }, 300);
            }

            frm._waiting_for_so_dialog = false;
            frm._so_dialog_instance    = null;
        }

        if (attempts >= max) {
            clearInterval(iv);
            frm._waiting_for_so_dialog = false;
            frm._so_dialog_instance    = null;
        }
    }, 100);
}


// =======================================================
// Process selected SO
// ── KEY FIX: only clear items when checkbox is ON ──
// =======================================================
function process_so_selected_dn(frm, so_name) {
    if (!so_name || so_name.trim() === '') return;

    // ── GUARD: do nothing if checkbox is OFF ──
    if (!frm.doc.update_delivery_note_type_to_delivery_a_001) {
        return;
    }

    frappe.db.exists('Sales Order', so_name).then(function(exists) {
        if (!exists) return;

        frm.set_value(
            'against_sales_order_to_delivery_a_001', so_name);

        frappe.call({
            method: "omsteel_test_001.omsteel_test_001"
                  + ".production_items_table"
                  + ".get_so_details_for_check_table_dn",
            args: {
                sales_order       : so_name,
                delivery_note_name: frm.doc.name || ''
            },
            callback: function(r) {
                if (r.message) {
                    populate_so_check_table_dn(frm, r.message);
                }
            }
        });

        // Only clear items table when in active mode
        frm.clear_table('items');
        frm.refresh_field('items');

        frappe.show_alert({
            message  : __(
                'Sales Order {0} set. Use scanner to add items.',
                [so_name]
            ),
            indicator: 'blue'
        }, 5);
    });
}


// =======================================================
// Validate items against SO
// =======================================================
function validate_items_against_so_dn(frm, sales_order) {
    if (!sales_order || sales_order === '0' ||
        sales_order.trim() === '') return;
    if (!frm.doc.items || !frm.doc.items.length) return;

    let items_data = frm.doc.items
        .filter(function(r) { return r.item_code; })
        .map(function(r) {
            return {
                item_code: r.item_code || '',
                batch_no : r.batch_no  || '',
                qty      : r.qty       || 0,
                rate     : r.rate      || 0,
                warehouse: r.warehouse || '',
                uom      : r.uom       || '',
                stock_uom: r.stock_uom || ''
            };
        });

    if (!items_data.length) return;

    frappe.call({
        method: "omsteel_test_001.omsteel_test_001"
              + ".production_items_table"
              + ".validate_dn_items_against_so",
        args: {
            sales_order       : sales_order,
            items             : JSON.stringify(items_data),
            delivery_note_name: frm.doc.name || '',
            scanner_qty       : parseFloat(
                frm.doc.batch_scanner_qty_delivery_note) || 0,
            scanner_batch     :
                frm.doc.batch_scanner_input_delivery_note || ''
        },
        freeze        : true,
        freeze_message: __('Validating items against Sales Order...'),
        callback: function(r) {
            if (!r || !r.message) return;
            let result = r.message;

            if (result.errors && result.errors.length) {
                frappe.msgprint({
                    title    : __('Validation Notes'),
                    message  : '<ul style="margin:0;padding-left:18px;">'
                             + result.errors.map(function(e) {
                                 return '<li>' + e + '</li>';
                               }).join('')
                             + '</ul>',
                    indicator: 'orange'
                });
            }

            if (result.updated_items &&
                result.updated_items.length) {
                apply_validated_items_dn(
                    frm, result.updated_items);
            }

            if (result.success) {
                frappe.show_alert({
                    message  : __(
                        'Items validated against Sales Order {0}',
                        [sales_order]),
                    indicator: 'green'
                }, 4);
            }
        },
        error: function(err) {
            console.error(
                'validate_dn_items_against_so error:', err);
        }
    });
}


// =======================================================
// Apply validated items
// =======================================================
function apply_validated_items_dn(frm, updated_items) {
    frm.doc.items.forEach(function(row) {
        let matched = updated_items.find(function(u) {
            return u.item_code === row.item_code &&
                   (u.batch_no || '') === (row.batch_no || '');
        });
        if (!matched) return;

        if (matched.qty != null) {
            frappe.model.set_value(
                row.doctype, row.name, 'qty', matched.qty);
        }
        if (matched.rate != null) {
            frappe.model.set_value(
                row.doctype, row.name, 'rate', matched.rate);
        }
        if (matched.price_list_rate != null) {
            frappe.model.set_value(
                row.doctype, row.name,
                'price_list_rate', matched.price_list_rate);
        }
        if (matched.against_sales_order &&
            !row.against_sales_order) {
            frappe.model.set_value(
                row.doctype, row.name,
                'against_sales_order',
                matched.against_sales_order);
        }
        if (matched.so_detail && !row.so_detail) {
            frappe.model.set_value(
                row.doctype, row.name,
                'so_detail', matched.so_detail);
        }
    });

    frm.refresh_field('items');
}


// =======================================================
// Reposition batch scanner section below items
// =======================================================
function reposition_batch_scanner_section_delivery_note(frm) {
    setTimeout(function() {
        let iw = frm.fields_dict['items'] &&
                 frm.fields_dict['items'].$wrapper;
        let bw = frm.fields_dict[
                    'scan_barcode_section_delivery_note'] &&
                 frm.fields_dict[
                    'scan_barcode_section_delivery_note'].$wrapper;

        if (!iw || !bw) return;

        let $is = iw.closest('.form-section');
        let $bs = bw.closest('.form-section');

        if ($is.length && $bs.length) {
            $bs.show().removeClass('hide-control');
            $bs.insertAfter($is);

            let $head =
                $bs.find('.section-head.collapsible').first();
            if ($head.length && $head.hasClass('collapsed')) {
                $head.trigger('click');
            } else {
                $bs.find('.section-body').show();
            }
        }
    }, 500);
}


// =======================================================
// Setup Enter key on scanner input
// =======================================================
function setup_batch_input_enter_key_delivery_note(frm) {
    let fd = frm.fields_dict['batch_scanner_input_delivery_note'];
    if (fd && fd.$input) {
        fd.$input
            .off('keypress.batch_enter')
            .on('keypress.batch_enter', function(e) {
                if (e.which === 13 &&
                    frm.batch_scanner_item &&
                    frm.doc.batch_scanner_warehouse_delivery_note) {
                    e.preventDefault();
                    frm.trigger('btn_add_batch_item_delivery_note');
                }
            });
    }
}


// =======================================================
// Warehouse selection dialog
// =======================================================
function show_warehouse_selection_dialog_delivery_note(
    frm, data, batch_no) {

    if (frm._batch_dialog_open) return;
    frm._batch_dialog_open = true;

    let dialog = new frappe.ui.Dialog({
        title : __('Select Warehouse'),
        fields: [
            {
                fieldname: 'warehouse_info',
                fieldtype: 'HTML',
                options  : `
                    <div style="margin-bottom:15px;padding:10px;
                                background:#f8f9fa;border-radius:5px;">
                        <strong>${__('Item Code')}:</strong>
                            ${data.item_code}<br>
                        <strong>${__('Item Name')}:</strong>
                            ${data.item_name || ''}<br>
                        <strong>${__('Batch')}:</strong>
                            ${batch_no}<br>
                        <strong>${__('UOM')}:</strong>
                            ${data.stock_uom}
                    </div>`
            },
            {
                fieldname: 'warehouse',
                label    : __('Warehouse'),
                fieldtype: 'Select',
                options  : data.warehouses.map(function(w) {
                    return w.warehouse;
                }),
                reqd     : 1,
                onchange : function() {
                    let sw  = dialog.get_value('warehouse');
                    let wh  = data.warehouses.find(function(w) {
                        return w.warehouse === sw;
                    });
                    if (wh) {
                        dialog.set_value('available_qty', wh.qty);
                        dialog.set_value('qty', wh.qty);
                    }
                }
            },
            {
                fieldname: 'available_qty',
                label    : __('Available Qty'),
                fieldtype: 'Float',
                read_only: 1
            },
            {
                fieldname: 'qty',
                label    : __('Required Qty'),
                fieldtype: 'Float',
                reqd     : 1
            }
        ],
        primary_action_label: __('Confirm'),
        primary_action: function(values) {
            let sw = data.warehouses.find(function(w) {
                return w.warehouse === values.warehouse;
            });

            if (values.qty > sw.qty) {
                frappe.msgprint(
                    __('Required qty exceeds available qty'));
                return;
            }

            set_batch_data_delivery_note(frm, {
                item_code: data.item_code,
                item_name: data.item_name,
                warehouse: sw.warehouse,
                qty      : values.qty,
                stock_uom: data.stock_uom,
                uom      : data.stock_uom
            }, batch_no, false);

            dialog.hide();
        }
    });

    dialog.onhide = function() {
        frm._batch_dialog_open = false;
    };

    dialog.set_value('warehouse', data.warehouses[0].warehouse);
    dialog.set_value('available_qty', data.warehouses[0].qty);
    dialog.set_value('qty', data.warehouses[0].qty);
    dialog.show();
}


// =======================================================
// Set scanned batch info into helper fields
// =======================================================
function set_batch_data_delivery_note(frm, data, batch_no,
                                       is_single_warehouse) {
    frm.batch_scanner_item          = data;
    frm.batch_scanner_current_batch = batch_no;

    let wv = data.warehouse ||
             frm.doc.set_warehouse ||
             frm.doc.batch_scanner_warehouse_delivery_note || '';

    if (frm.fields_dict['batch_scanner_qty_delivery_note']) {
        frm.set_value(
            "batch_scanner_qty_delivery_note", data.qty || 0);
    }
    if (frm.fields_dict['batch_scanner_warehouse_delivery_note']) {
        frm.set_value(
            "batch_scanner_warehouse_delivery_note", wv);
    }
    if (frm.fields_dict['batch_scanner_item']) {
        frm.set_value("batch_scanner_item", data.item_code || '');
    }
    if (frm.fields_dict['batch_scanner_current_batch']) {
        frm.set_value(
            "batch_scanner_current_batch", batch_no || '');
    }

    frappe.show_alert({
        message  : __('Batch scanned successfully') + '<br>' +
                   __('Item')      + ': ' + data.item_code + '<br>' +
                   __('Warehouse') + ': ' +
                       (wv || __('Not set')) + '<br>' +
                   __('Qty')       + ': ' + (data.qty || 0) + '<br>' +
                   __('UOM')       + ': ' + data.stock_uom,
        indicator: 'green'
    }, 5);

    if (!is_single_warehouse &&
        frm.fields_dict['batch_scanner_qty_delivery_note']) {
        frm.fields_dict['batch_scanner_qty_delivery_note']
            .$input.focus().select();
    }
}


// =======================================================
// Clear scanner helper fields
// =======================================================
function clear_scanner_data_delivery_note(frm) {
    [
        'batch_scanner_input_delivery_note',
        'batch_scanner_qty_delivery_note',
        'batch_scanner_warehouse_delivery_note',
        'batch_scanner_item',
        'batch_scanner_current_batch'
    ].forEach(function(fn) {
        if (frm.fields_dict[fn]) frm.set_value(fn, '');
    });
    frm.batch_scanner_item          = null;
    frm.batch_scanner_current_batch = null;
}





// -------------- V_2 --------------------
// =======================================================
// Hide / Show "Add Row" buttons in items grid
// =======================================================
function set_items_add_row_buttons_visibility(frm, hide) {
    let items_fd = frm.fields_dict['items'];
    if (!items_fd || !items_fd.$wrapper) return;

    let $wrapper = items_fd.$wrapper;

    function apply() {
        if (hide) {
            $wrapper.find('.grid-add-row').hide();
            $wrapper.find('.grid-add-multiple-rows').hide();
        } else {
            $wrapper.find('.grid-add-row').show();
            $wrapper.find('.grid-add-multiple-rows').show();
        }
    }

    apply();

    setTimeout(function() { apply(); }, 200);
    setTimeout(function() { apply(); }, 600);
}




// ----------- ====== ---------------







// =======  END batch_scanner_input "Delivery Note" V_2 ========
// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================



// ===============================================================
// ===============================================================



//// -----------------------------------------------------------------------
//// ========================================================================
//// ========================================================================
//// =======  START Sales Order Price Fetcher for Delivery Notes  ========
//
//
//
//
//frappe.ui.form.on("Delivery Note", {
//    validate: function(frm) {
//        frm.doc.items.forEach(function(item) {
//            if (item.item_code && frm.doc.customer && !item.__rate_fetched) {
//                item.__rate_fetched = true;
//
//                fetch_sales_order_rate(frm, item);
//            }
//        });
//    }
//});
//
//function fetch_sales_order_rate(frm, item) {
//    frappe.call({
//        method: "omsteel_test_001.omsteel_test_001.production_items_table.get_last_sales_order_rate",
//        args: {
//            item_code: item.item_code,
//            customer: frm.doc.customer
//        },
//        async: false,
//        callback: function(r) {
//            if (r.message) {
//                frappe.model.set_value(item.doctype, item.name, "rate", r.message);
//
//                frappe.show_alert({
//                    message: __('تم جلب سعر {0}: {1}', [item.item_code, r.message]),
//                    indicator: 'green'
//                }, 3);
//            }
//        }
//    });
//}
//
//
//
//
//// =======  END  Sales Order Price Fetcher for Delivery Notes ========
//// -----------------------------------------------------------------------
//// ========================================================================
//// ========================================================================



// ===============================================================
// ===============================================================








// ----------------------------------------------------------------
// ----------------------------------------------------------------






// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================
// =======  START  Clear specific fields when duplicating Work Order ========




frappe.ui.form.on("Work Order", {
    onload: function (frm) {
        if (!frm.is_new()) return;
        if (frm.__dup_clear_done) return;

        const has_data =
            !!frm.doc.shift_type_a_010 ||
            (frm.doc.material_transfer_for_manufacture_khattab_a_01_a || []).length > 0 ||
            (frm.doc.manufacture_khattab_a_01_a || []).length > 0 ||
            (frm.doc.production_downtime_khattab_a_01_a_01_a || []).length > 0;

        if (!has_data) return;

        frm.__dup_clear_done = true;

        frm.set_value("shift_type_a_010", null);

        frm.clear_table("material_transfer_for_manufacture_khattab_a_01_a");
        frm.clear_table("manufacture_khattab_a_01_a");
        frm.clear_table("production_downtime_khattab_a_01_a_01_a");

        frm.refresh_field("material_transfer_for_manufacture_khattab_a_01_a");
        frm.refresh_field("manufacture_khattab_a_01_a");
        frm.refresh_field("production_downtime_khattab_a_01_a_01_a");

        frappe.show_alert({
            message: __("تم مسح الحقول والجداول عند عمل Duplicate"),
            indicator: "orange"
        }, 3);
    }
});









// =======  END  Clear specific fields when duplicating Work Order ========
// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================



// ===============================================================
// ===============================================================








// ----------------------------------------------------------------
// ----------------------------------------------------------------





// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================
// =======  START  Sync Popup Quantity to Custom Field in Work Order "split_manufacturing_qty_based_on_selection" ========




frappe.ui.form.on('Work Order', {
    refresh: function(frm) {
        $(document).off('shown.bs.modal.wo_qty_monitor');

        $(document).on('shown.bs.modal.wo_qty_monitor', function(e) {
            var $modal = $(e.target);

            var $qty_field = $modal.find('[data-fieldname="qty"] input');
            var $process_loss_field = $modal.find('[data-fieldname="consider_process_loss"]');

            if (frm.doc.doctype === 'Work Order' && $qty_field.length > 0) {

                var sync_and_save = function() {
                    var qty_val = parseFloat($qty_field.val());
                    if (!isNaN(qty_val)) {

                        frm.set_value('split_manufacturing_qty_based_on_selection', qty_val);

                        frappe.call({
                            method: "frappe.client.set_value",
                            args: {
                                doctype: "Work Order",
                                name: frm.doc.name,
                                fieldname: "split_manufacturing_qty_based_on_selection",
                                value: qty_val
                            },
                            callback: function(r) {
                                if(!r.exc) {
                                    console.log("Split Qty Saved: " + qty_val);
                                }
                            }
                        });
                    }
                };


                $modal.find('.btn-primary').on('click', function() {
                    setTimeout(sync_and_save, 200);
                });
            }
        });
    }
});






frappe.ui.form.on('Work Order', {
    refresh: function(frm) {
        frm.remove_custom_button('اهلاك المواد');
    }
});








// =======  END  Sync Popup Quantity to Custom Field in Work Order "split_manufacturing_qty_based_on_selection" ========
// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================



// ===============================================================
// ===============================================================








// ----------------------------------------------------------------
// ----------------------------------------------------------------




// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================
// =======  START  Retrieve Qty To Manufacture From Work Order document "split_manufacturing_qty_based_on_selection" ========





frappe.ui.form.on("Stock Entry", {
    refresh: function(frm) {
        if (frm.doc.docstatus === 0 && frm.doc.stock_entry_type === 'Manufacture' && frm.doc.bom_check === 0) {

            const btn = frm.add_custom_button(__('BOM_v2'), function() {

                let process_update = function() {
                    btn.prop('disabled', true);

                    frappe.call({
                        method: "omsteel_test_001.omsteel_test_001.production_items_table.update_stock_entry_items_v2",
                        args: {
                            "doc": frm.doc.name
                        },
                        freeze: true,
                        freeze_message: __("جاري تحديث المواد..."),
                        callback: function(response) {
                            btn.prop('disabled', false);
                            if (!response.exc) {
                                if (response.message) {
                                    frappe.show_alert({
                                        message: __(response.message),
                                        indicator: 'green'
                                    });
                                }
                                frm.reload_doc();
                            }



////                            -----------------------------------------
//
//
//
//                           frappe.call({
//                            method: "omsteel_test_001.omsteel_test_001.production_items_table.create_outward_batch_bundle_for_manufacture",
//                            args: {
//                                "doc": frm.doc.name
//                            },
//                            callback: function(r) {
//                                if (r.message && r.message.success) {
//                                    frappe.show_alert({
//                                        message: __('Bundles created: {0}', [r.message.bundles_created]),
//                                        indicator: 'green'
//                                    });
//
//                                    frm.reload_doc();
//                                    // window.location.reload();
//
//                                } else {
//
//                                    const err_msg = (r.message && r.message.error) ? r.message.error : __("Failed to create bundles");
//                                    frappe.show_alert({
//                                        message: err_msg,
//                                        indicator: 'red'
//                                    });
//
//                                    console.error("create_outward_batch_bundle_for_manufacture response:", r);
//                                }
//
//
//                                btn.prop('disabled', false);
//                            },
//                            error: function(err) {
//                                console.error("Error creating bundles:", err);
//                                frappe.show_alert({ message: __("Error creating bundles"), indicator: 'red' });
//                                btn.prop('disabled', false);
//                            }
//                        });
//
////                            -----------------------------------------



                        },
                        error: function(err) {
                            console.error("Error updating stock entry items:", err);
                            frappe.show_alert({ message: __("حدث خطأ أثناء التحديث"), indicator: 'red' });
                            btn.prop('disabled', false);
                        }
                    });

                };

                if (frm.is_new()) {
                    frappe.confirm(__("يجب حفظ المستند أولاً قبل تحديث المواد. هل تريد الحفظ والمتابعة؟"), function() {
                        frm.save().then(() => {
                            process_update();
                        });
                    });
                } else {
                    if (frm.is_dirty()) {
                        frappe.msgprint(__("الرجاء حفظ التغييرات المعلقة أولاً."));
                    } else {
                        process_update();
                    }
                }
            });

            btn.addClass('btn-warning').css({
                'color': 'white',
                'font-weight': 'bold',
                'background-color': '#274472'
            });
        }
    }
});








// =======  END  Retrieve Qty To Manufacture From Work Order document "split_manufacturing_qty_based_on_selection" ========
// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================






// ===============================================================
// ===============================================================



// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================
// =======  START  Hide "BOM_v2" Button in Stock Entry type: Manufacture ========



frappe.ui.form.on('Stock Entry', {

    onload: function(frm) {
        hide_bom_v2_button(frm);
    },

    refresh: function(frm) {
        hide_bom_v2_button(frm);
    }

});

function hide_bom_v2_button(frm) {
    if (frm.doc.stock_entry_type === 'Manufacture') {
        frm.remove_custom_button('BOM_v2');
    }
}



// =======  END  Hide "BOM_v2" Button in Stock Entry type: Manufacture ========
// -----------------------------------------------------------------------
// ========================================================================
// ========================================================================








//// ============================================================
//// ============================================================
//=====  START  Validates and updates the rate for Finished Good (is_finished_item = 1) =======




//frappe.ui.form.on('Stock Entry', {
//
//    validate: function (frm) {
//        if (frm.doc.stock_entry_type === 'Manufacture') {
//            if (frm.is_new() || frm.doc.__islocal) {
//                frappe.show_alert({
//                    message: __('Document is new '),
//                    indicator: 'orange'
//                });
//                return;
//            }
//
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.validate_finished_good_rate",
//                args: {
//                    doc: frm.doc.name
//                },
//                callback: function (r) {
//                    if (!r.exc) {
//                        frappe.show_alert({
//                            message: __('Validates and updates the rate for Finished Good test_2'),
//                            indicator: 'blue'
//                        });
//                        frm.reload_doc();
//                    }
//                }
//            });
//        }
//
//    }
//
//
////    on_submit: function (frm) {
////        if (frm.doc.stock_entry_type === 'Manufacture') {
////            frappe.call({
////                method: "omsteel_test_001.omsteel_test_001.production_items_table.validate_finished_good_rate",
////                args: {
////                    doc: frm.doc.name
////                },
////                callback: function (r) {
////                    if (!r.exc) {
////                        frappe.show_alert({
////                            message: __('Finished Good rate updated on submit'),
////                            indicator: 'green'
////                        });
////                        frm.reload_doc();
////                    }
////                }
////            });
////        }
////    }
//


//});





// ---------------------------------------------
//frappe.ui.form.on('Stock Entry', {
//    validate: function (frm) {
////    after_save: function (frm) {
//        if (frm.doc.stock_entry_type === 'Manufacture') {
//            frappe.call({
//                method: "omsteel_test_001.omsteel_test_001.production_items_table.validate_finished_good_rate",
//                args: {
//                    doc: frm.doc.name
//                },
//                callback: function (r) {
//                    if (!r.exc) {
//                        frappe.show_alert({
//                            message: __('Validates and updates the rate for Finished Good test_2'),
//                            indicator: 'blue'
//                        });
//                        frm.reload_doc();
//                    }
//                }
//            });
//        }
//    }
//});



//=====  END  Validates and updates the rate for Finished Good (is_finished_item = 1) =======
//// ============================================================
//// ============================================================






// ===============================================================
// ===============================================================




// ----------------------------------------------------------------
// ----------------------------------------------------------------





// ===============================================================
// ===============================================================






// ===============================================================
// ===============================================================
// ===============================================================









// ===============================================================
// ===============================================================
// ===============================================================










// ===============================================================
// ===============================================================
// ===============================================================









// ===============================================================
// ===============================================================
// ===============================================================








// ===============================================================
// ===============================================================
// ===============================================================









// ===============================================================
// ===============================================================
// ===============================================================









// ===============================================================
// ===============================================================
// ===============================================================









// ===============================================================
// ===============================================================
// ===============================================================








// ===============================================================
// ===============================================================
// ===============================================================








// ===============================================================
// ===============================================================
// ===============================================================






// ===============================================================
// ===============================================================
// ===============================================================







// ===============================================================
// ===============================================================
// ===============================================================







// ===============================================================
// ===============================================================
// ===============================================================











// ===============================================================
// ===============================================================
// ===============================================================












// ===============================================================
// ===============================================================
// ===============================================================




































//   ================================================================
//   ================================================================
//   ================================================================
//   ================================================================


