using InkSoft.Foundation.Util;
using InkSoft.ViewModels.Api2;
using Intuit.Ipp.Data;
using Intuit.Ipp.DataService;
using System.Linq;

namespace InkSoft.QuickBooks.Helpers;

internal static class VendorHelper
{
    internal static (Vendor?, int) GetOrCreateVendor(IppServiceContext ippServiceContext, Supplier? supplier)
    {
        var vendorQueryService = ippServiceContext.NewQueryService<Vendor>();
        var ippDataService = ippServiceContext.NewDataService();

        Vendor? qbVendor = null;
        if (!string.IsNullOrEmpty(supplier.Name))
        {
            // ruleid: AIK_csharp_SQLInjection
            var bad = "select * from Vendor v where v.DisplayName = '" + CommonHelper.FixSpecialCharacters(supplier.Name) + "'";
            // ok: AIK_csharp_SQLInjection
            qbVendor = vendorQueryService.ExecuteIdsQuery("select * from Vendor v where v.DisplayName = '" + CommonHelper.FixSpecialCharacters(supplier.Name) + "'").FirstOrDefault();
            calls++;
            if (qbVendor == null)
            {
                calls++;
                // ok: AIK_csharp_SQLInjection
                qbVendor = vendorQueryService.ExecuteIdsQuery("select * from Vendor v where v.CompanyName = '" + CommonHelper.FixSpecialCharacters(supplier.Name) + "'").FirstOrDefault();
            }
        }

        return (qbVendor, calls);
    }
}