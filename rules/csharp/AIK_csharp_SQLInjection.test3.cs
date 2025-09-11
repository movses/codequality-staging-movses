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
        int calls = 0;
        var vendorQueryService = ippServiceContext.NewQueryService<Vendor>();
        var ippDataService = ippServiceContext.NewDataService();

        if (supplier == null)
            return (null, 0);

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

        if (qbVendor == null)
        {
            calls++;
            qbVendor = SaveVendor(ippDataService, supplier);
        }

        return (qbVendor, calls);
    }

    private static Vendor? SaveVendor(IDataService ippDataService, Supplier? supplier)
    {
        if (supplier == null)
            return null;

        var qbVendor = new Vendor
        {
            CompanyName = supplier.Name,
            DisplayName = supplier.Name,
            Title = supplier.Name
        };

        if (qbVendor.Title.Length > 15)
        {
            while (qbVendor.Title.Length > 15 && qbVendor.Title.Contains(' '))
                qbVendor.Title = qbVendor.Title[..qbVendor.Title.LastIndexOf(' ')].Trim();
            if (qbVendor.Title.Length == 0)
                qbVendor.Title = supplier.Name[..15];
        }

        if (!supplier.OrderEmailTo.IsNullOrEmpty() && supplier.OrderEmailTo.Contains('@') && supplier.OrderEmailTo.LastIndexOf('.') > supplier.OrderEmailTo.IndexOf('@'))
        {
            qbVendor.PrimaryEmailAddr = new EmailAddress
            {
                Address = supplier.OrderEmailTo
            };
        }

        return ippDataService.Add(qbVendor);
    }
}